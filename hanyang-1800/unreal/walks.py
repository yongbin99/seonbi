"""Ways of the people and animals that walk through the market streets; used by plan.py.
Every way is a closed line walked in one direction at one speed, so those on it keep their distance. The ways lie beside each other and nest round the corner of Namdaemunno without crossing.
Two run up and down Jongno, one joins its western half with Namdaemunno, one the eastern half."""
import math,numpy as np
try:from scipy import ndimage
except ImportError:ndimage=None # only place_at is needed then (look.py)
STRIDE=dict(por1=1.270,por2=1.274,por3=1.274,por4=1.274,por5=1.274,yang1=1.149,yang2=1.174,wom1=.926,wom2=.923,wom3=.926,wom4=.923,boy1=.864,yang0=1.1446,por0=1.2679,wom0=.9344,boy0=.9772,ofw0=1.1464,stw0=1.1446,bea0=1.286,bea1=1.286,choh=1.286,gama=1.286,pyeong=1.286,min0=1.286,cou0=1.286,run0=1.281,lea0=1.281,spe0=1.281,cle0=1.119,cle1=1.119,gro0=1.252,mon0=1.135,moh0=1.135,mow0=1.274,nov0=.977,nun0=.927,nuw0=.927,tack=1.08,rid0=1.08,rid1=1.08,ox=1.12,pony=1.08,dog=.78,rat=.16) # metres per loop of the movement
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
def edge(p,x,z): # how far a point lies outside the closed line p; negative within
    d=1e9;c=False
    for (a,b),(u,v) in zip(p,p[1:]+p[:1]):
        k,l=u-a,v-b;t=min(max(((x-a)*k+(z-b)*l)/(k*k+l*l),0),1);d=min(d,math.hypot(x-a-k*t,z-b-l*t))
        if (b>z)!=(v>z) and x<k*(z-b)/l+a:c=not c
    return -d if c else d
_BB={}
def inside(P,x,z,e=.4): # is this inside one of the plots of yards.json: a place, a turn and four edges, or a list of corners?
    for q in P:
        if isinstance(q[0],list):
            b=_BB.get(id(q)) or _BB.setdefault(id(q),(min(v[0] for v in q),max(v[0] for v in q),min(v[1] for v in q),max(v[1] for v in q)))
            if b[0]-e<x<b[1]+e and b[2]-e<z<b[3]+e and edge(q,x,z)<e:return True
            continue
        X,Z,r,a0,b0,a1,b1=q;c,s=math.cos(r),math.sin(r);a=(x-X)*c-(z-Z)*s;b=(x-X)*s+(z-Z)*c
        if a0-e<a<a1+e and b0-e<b<b1+e:return True
    return False
def short(w,P,R=(),O=(),e=1.,cut=None): # a way without the stretch that cuts into a plot or lies in a brook (R) away from its bridges (O), and where what walks on it is now: None for those who walked in the part that is gone
    p=np.array(w['p']);n=len(p);k=np.array([inside(P,x,z,e) for x,_,z in p]) if cut is None else cut
    if len(O):k|=wet(R,[(0,*q) for q in p])&(np.hypot(p[:,None,0]-np.array(O)[None,:,0],p[:,None,2]-np.array(O)[None,:,1]).min(1)>8)
    if not k.any():return w,lambda s:s
    u=w['l']/n;gap=lambda i,j:np.hypot(*(p[i%n]-p[j%n])[[0,2]]);best=None;off=np.where(np.diff(np.r_[k[-1],k].astype(int))==-1)[0] # where the way comes out again
    runs=[];cut=lambda i:next(j for j in range(1,n+1) if k[(i+j)%n]) # free stretches: start and length
    for i in off:runs.append((int(i),cut(int(i))))
    for i,m in runs: # one free stretch, there and back on the same side
        if m>40 and gap(i+3,i+m-4)<4 and (best is None or m>best[1]):best=([(i+3,m-6)],m)
    for a,(i,m) in enumerate(runs): # two stretches on both sides of a plot that is touched only by the way out or only by the way back
        for j,l in runs[a+1:]:
            if m+l>40 and gap(i+m-4,j+3)<4 and gap(j+l-4,i+3)<4 and (best is None or m+l>best[1]):best=([(i+3,m-6),(j+3,l-6)],m+l)
    if best is None:return None,lambda s:None
    R=[];old=[]
    for h,(i,m) in enumerate(best[0]):
        t=[(i+j)%n for j in range(m)];R.append(p[t]);old.append((i,m));q=best[0][(h+1)%len(best[0])][0];c=p[(i+m-1)%n];d=p[q%n];R.append(c+(d-c)*np.linspace(0,1,2+int(np.hypot(*(d-c)[[0,2]])/u))[1:-1,None])
    r=np.concatenate(R);z=0
    for h in range(0,len(R),2): # round turns
        z+=len(R[h]);y=np.arange(z-3,z+len(R[h+1])+3);z+=len(R[h+1])
        for _ in range(8):q=r.copy();q[y%len(r)]=(r[(y-1)%len(r)]+2*r[y%len(r)]+r[(y+1)%len(r)])/4;r=q
    l=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[r,r[:1]][:,[0,2]],axis=0).T))];m=len(r);t=np.arange(m)*l[-1]/m;c=np.r_[r,r[:1]];f=np.stack([np.interp(t,l,c[:,i]) for i in range(3)],1).round(3)
    def at(s):
        i=s/u;b=0
        for h,(a,m_) in enumerate(old):
            d=(i-a)%n
            if d<m_-1:return round(float(np.interp(b+d,np.arange(len(l)),l)),2)
            b+=m_+len(R[2*h+1])
        return None
    return dict(w,l=round(float(l[-1]),3),p=f.tolist()),at
def wet(R,l): # which of these stand in one of the brooks of yards.json
    a=np.array([(e[1],e[3]) for e in l]);o=np.zeros(len(a),bool)
    for r in R:
        r=np.array(r);k=np.where((a>r[:,:2].min(0)-4).all(1)&(a<r[:,:2].max(0)+4).all(1))[0]
        for p,q in zip(r[:-1],r[1:]) if len(k) else ():d=q[:2]-p[:2];t=np.clip((a[k]-p[:2])@d/max(d@d,1e-9),0,1);o[k]|=np.hypot(*(a[k]-p[:2]-t[:,None]*d).T)<p[2]+(q[2]-p[2])*t+.1
    return o
_LT=None
def later(p): # which of these places the areas built later need for themselves (taken.npz, by the square metre)
    global _LT
    import os
    if _LT is None:f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'taken.npz');_LT=np.unpackbits(np.load(f)['b']).reshape(8192,8192).astype(bool) if os.path.exists(f) else np.zeros((1,1),bool)
    p=np.array(p,float).reshape(-1,2);i=np.floor(p[:,0]+3655).astype(int);j=np.floor(p[:,1]+4651).astype(int);ok=(i>=0)&(j>=0)&(i<_LT.shape[1])&(j<_LT.shape[0]);o=np.zeros(len(p),bool);o[ok]=_LT[j[ok],i[ok]];return o
def together(*names): # what several plans hold, as one: the ways are numbered on, and nothing of the streets stands inside a yard
    import json,os;H=os.path.dirname(os.path.abspath(__file__));o={};Y=json.load(open(H+'/yards.json')) if os.path.exists(H+'/yards.json') else {};B=Y.get('plots',())
    for f in names:
        q=Y if f=='yards' else json.load(open(os.path.join(H,f+'.json')));n=len(o.get('ways',()));at={}
        if f!='yards':import moved;moved.apply(q)
        if f!='yards' and B:
            for k in('things','people'):l=[e for e in q.get(k,()) if not inside(B,e[1],e[3])];q[k]=[e for e,w,v in zip(l,wet(Y.get('brooks',()),l),later([(e[1],e[3]) for e in l])) if not w and not v] if l else l
            if q.get('things'):t=np.concatenate([np.array(w['p'])[:,[0,2]] for w in Y['ways']]);near={(a+i,b+j) for a,b in {tuple(v) for v in np.floor(t).astype(int).tolist()} for i in(-1,0,1) for j in(-1,0,1)};q['things']=[e for e in q['things'] if e[0][:3]!='M_x' or (math.floor(e[1]),math.floor(e[3])) not in near or np.hypot(t[:,0]-e[1],t[:,1]-e[3]).min()>.6] # nor small things where those of the offices walk
            gone=0;m0=len(q.get('movers',()))
            for i,w in enumerate(q.get('ways',())):v,at[i]=short(w,B,Y.get('brooks',()),Y.get('over',()));gone+=v is None;q['ways'][i]=v or w
            if m0:q['movers']=[[e[0],e[1],v]+e[3:] for e in q['movers'] for v in(at[e[1]](e[2]),) if v is not None];print(f,'ways left out',gone,'walkers left out',m0-len(q['movers']))
            if m0 and q.get('things'): # nor small things across a way that is walked
                import plan;t=np.concatenate([np.array(q['ways'][i]['p'])[:,[0,2]] for i in {m[1] for m in q['movers']}]);near={(a+i,b+j) for a,b in {tuple(v) for v in np.floor(t).astype(int).tolist()} for i in(-1,0,1) for j in(-1,0,1)}
                def free(e):
                    if e[0][:3]!='M_x' or e[0] in('M_x_plank','M_x_slab','M_x_brg') or (math.floor(e[1]),math.floor(e[3])) not in near:return True
                    d=t[(np.abs(t-[e[1],e[3]])<4).all(1)]-[e[1],e[3]];c,s=math.cos(e[4]),math.sin(e[4]);u,v=d[:,0]*c-d[:,1]*s,d[:,0]*s+d[:,1]*c;x0,x1,z0,z1=plan.foot(e[0][2:]);return not len(d) or np.hypot(np.maximum(np.maximum(x0-u,u-x1),0),np.maximum(np.maximum(z0-v,v-z1),0)).min()>.2
                k=len(q['things']);q['things']=[e for e in q['things'] if free(e)];print(f,'things off the ways',k-len(q['things']))
        for k in('things','people','ways','movers','gone','zones'):o.setdefault(k,[]).extend([[e[0],e[1]+n]+e[2:] for e in q['movers']] if k=='movers' else q.get(k,()))
    return o
