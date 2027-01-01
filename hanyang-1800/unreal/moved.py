"""The main road to Hyehwamun runs west of the shrine Gyeongmogung, not through it as the first version had it (jongno/js/dongbu.js). What stood along
the old line now stands along the new one, and what was in the way there changes places with it. The two lines are the same as in dongbu.js.
The road past Changuigung goes round the lot now (jongno/js/changui.js), and what stood along it with it.
The road to the west outside Donuimun and the road to Mapo have a new course too (jongno/js/seogyo.js): what stood along the old ones goes with them."""
import json,math,os,re,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));J=HERE+'/../jongno/'
def lines():
    s=open(J+'js/dongbu.js').read();return [np.array(json.loads(re.search(r'const '+k+r'=(\[\[.*?\]\]);',s).group(1)),float) for k in('OLD','NEW','BED')]
class Line:
    def __init__(s,P):s.P=P;s.d=np.diff(P,axis=0);s.L=np.hypot(*s.d.T);s.s=np.r_[0,np.cumsum(s.L)];s.l=s.s[-1]
    def of(s,x,z): # how far along, how far to the side, distance
        q=np.array([x,z])-s.P[:-1];t=np.clip((q*s.d).sum(1)/s.L**2,0,1);e=q-s.d*t[:,None];h=np.hypot(*e.T);i=int(h.argmin());c=s.d[i]/s.L[i];return (s.s[i]+t[i]*s.L[i])/s.l,float(q[i]@[-c[1],c[0]]),float(h[i])
    def at(s,u,d):
        a=min(max(u,0),1)*s.l;i=min(int(np.searchsorted(s.s,a,'right'))-1,len(s.L)-1);c=s.d[i]/s.L[i];p=s.P[i]+c*(a-s.s[i]);return p[0]-c[1]*d,p[1]+c[0]*d,math.atan2(c[0],c[1])
def west(): # the roads outside Donuimun: old and new, in pairs; the last number: how far along the new one everything is left out, because it is there already
    s=open(J+'js/seogyo.js').read();U,A,B=[json.loads(re.search(r'\b'+k+r'=(\[\[.*?\]\])[;,]',s).group(1)) for k in('U','OLDU','OLDM')];L=[Line(np.array(p,float)) for p in(A,U,B,U[:10]+[[-1538,457]])];return [(L[0],L[1],-1.),(L[2],L[3],L[1].s[9]+14)]
WB=json.load(open(HERE+'/yards.json')).get('deck',[]) if os.path.exists(HERE+'/yards.json') else [] # bridges of the later areas: x, z, turn, height, for some half length and half width
def deck(x,z):
    for X,Z,r,y,*e in WB:
        c,s=math.cos(r),math.sin(r);u=(x-X)*c-(z-Z)*s;v=(x-X)*s+(z-Z)*c
        if e:
            if abs(u)<e[0] and abs(v)<e[1]:return y
            continue
        if z<-2000 and abs(u)<8.4 and abs(v)<1.9:return y
        if z>-2000 and abs(u)<5.6 and abs(v)<4.6:return y+.35*(1-(u/5.6)**2)
def lot(): # the road west of Changuigung: old and new
    s=open(J+'js/changui.js').read();return [Line(np.array(json.loads(re.search(r'\b'+k+r'=line\((\[\[.*?\]\])\)',s).group(1)),float)) for k in('LO','LU')]
O=N=None;DECK=(1311.2,1318.,-82.4,-68.8,27.90) # the bridge of Jongno over the stream that was moved west: x, x, z, z, height of its stones
W_=20. # half the width of the strip
def init():
    global O,N,BED,_H,_W,WR,CU
    if O is None:
        from PIL import Image
        O,N,BED=map(Line,lines());WR=west();CU=lot();a=np.asarray(Image.open(J+'data/height.png').convert('RGB')).astype(float);_H=(a[...,0]*256+a[...,1])*.04-20;_W=json.load(open(J+'data/world.json'))
def ground(x,z):return DECK[4] if on(x,z) else raw(x,z)
def raw(x,z):
    u=(x-_W['x0'])/4;v=(z-_W['z0'])/4;i,j=int(u),int(v);f,g=u-i,v-j;h=_H;return (h[j,i]*(1-f)+h[j,i+1]*f)*(1-g)+(h[j+1,i]*(1-f)+h[j+1,i+1]*f)*g
def on(x,z):return DECK[0]<x<DECK[1] and DECK[2]<z<DECK[3]
def move(x,z,way=False): # new place and turn, or None where nothing changes, False where it must go
    init()
    if -2320<x<-1290 and -520<z<470:
        q=[(o.of(x,z),o,n,l) for o,n,l in WR];q=[v for v in q if v[0][2]<W_ and .5<v[0][0]*v[1].l<v[1].l-.5]
        if not q:return None
        a,o,n,l=min(q,key=lambda v:v[0][2]);X=n.at(a[0],a[1]);return False if a[0]*n.l<l and not way else (X[0],X[1],X[2]-o.at(a[0],0)[2])
    if -1030<x<-762 and -1240<z<-570:
        o,n=CU;a=o.of(x,z)
        if a[2]>17 or not .5<a[0]*o.l<o.l-.5:return None
        X=n.at(a[0],a[1]);return X[0],X[1],X[2]-o.at(a[0],0)[2]
    if 1300<x<1395 and -330<z<14 and not on(x,z) and BED.of(x,z)[2]<3.3:return False # in the water
    if on(x,z):return x,z,0.
    if not(1180<x<1640 and -1700<z<-440):return None
    a=O.of(x,z);b=N.of(x,z)
    if min(a[2],b[2])>W_ or not 0<a[0]<1 or not 0<b[0]<1:return None
    A,B,q=(O,N,a) if a[2]<=b[2] else (N,O,b)
    if A is N and abs(q[1])<9.:return False
    X=B.at(q[0],q[1]);Y=A.at(q[0],q[1]);return X[0],X[1],X[2]-Y[2]
_L=None
def lift(q): # the ground that was levelled after the streets had been filled (lift.npz): what stands on it goes up or down with it
    global _L
    if _L is None:
        z=np.load(HERE+'/lift.npz') if os.path.exists(HERE+'/lift.npz') else None;_L=np.zeros((4097,4097),np.float32)
        if z is not None:_L.ravel()[z['i']]=z['h']/100.
    def at(x,z):
        x=(np.asarray(x,float)+3655)/2;z=(np.asarray(z,float)+4651)/2;i=np.clip(x.astype(int),0,4095);j=np.clip(z.astype(int),0,4095);f=np.clip(x-i,0,1);g=np.clip(z-j,0,1);a,b,c,d=_L[j,i],_L[j,i+1],_L[j+1,i],_L[j+1,i+1]
        return (a*(1-f)+b*f)*(1-g)+(c*(1-f)+d*f)*g,((b-a)*(1-g)+(d-c)*g)/2,((c-a)*(1-f)+(d-b)*f)/2
    for k in('things','people'):
        l=q.get(k,())
        if not l:continue
        h,a,b=at([e[1] for e in l],[e[3] for e in l])
        for i in np.where(np.abs(h)+np.abs(a)+np.abs(b)>.004)[0]:
            e=l[i]
            if on(e[1],e[3]):continue
            e=[*e[:2],round(e[2]+float(h[i]),3),*e[3:]]
            if k=='things':e[5]=round(e[5]+float(a[i]),4);e[6]=round(e[6]+float(b[i]),4)
            l[i]=e
    for w in q.get('ways',()):
        p=np.array(w['p'],float);h=np.array(at(p[:,0],p[:,2])[0])
        if (np.abs(h)>.004).any():h[[on(x,z) for x,_,z in p]]=0;p[:,1]+=h;w['p']=p.round(3).tolist()
    if WB: # over the bridges of the later areas
        for k in('things','people'):q[k]=[[*e[:2],d+.01,*e[3:]] if d is not None else e for e in q.get(k,()) for d in(deck(e[1],e[3]),)]
        for w in q.get('ways',()):w['p']=[[x,y if d is None else round(d,3),z] for x,y,z in w['p'] for d in(deck(x,z),)]
    return q
def _foot(k,_c={}): # outline of what stands between knee and head height
    if k not in _c:import touch;p=touch.load(k)[0];q=p[(p[:,1]>.15)&(p[:,1]<1.7)];q=q if len(q) else p;_c[k]=[*np.percentile(q[:,0],[.2,99.8]),*np.percentile(q[:,2],[.2,99.8])]
    return _c[k]
def clear(T,ways,gap=.35): # goods beside the new road to the west that now stand in the way of those who walk there are left out
    w=[np.array(v['p'],float)[:,[0,2]] for v in ways];w=np.concatenate(w) if w else np.zeros((0,2));w=w[(w[:,0]>-2330)&(w[:,0]<-1290)&(w[:,1]>-530)&(w[:,1]<660)];R=[];n=0
    for e in T:
        if len(w) and -2320<e[1]<-1290 and -520<e[3]<650 and e[0][:4] in('M_d_','M_s_','M_x_') and e[0] not in('M_x_plank','M_x_slab','M_x_brg'):
            x0,x1,z0,z1=_foot(e[0]);a,b=w[:,0]-e[1],w[:,1]-e[3];c,s=math.cos(e[4]),math.sin(e[4]);u,v=a*c-b*s,a*s+b*c
            if np.hypot(np.maximum(np.maximum(x0-u,u-x1),0),np.maximum(np.maximum(z0-v,v-z1),0)).min()<gap:n+=1;continue
        R.append(e)
    return R,n
def apply(q):
    init();n=[0,0,0]
    for k in('things','people'):
        R=[]
        for e in q.get(k,()):
            m=move(e[1],e[3])
            if m is False:n[1]+=1;continue
            if m:n[0]+=1;h=min(max(e[2]-raw(e[1],e[3]),-.05),.6);e=[e[0],m[0],ground(m[0],m[1])+h,m[1],e[4]+m[2],*e[5:]]
            R.append(e)
        q[k]=R
    bad=set()
    for i,w in enumerate(q.get('ways',())):
        k=np.array([x<-1200 and move(x,z) is False for x,_,z in w['p']])
        if k.any(): # the roads to Mapo and to the west now share their first stretch: those who walk to Mapo turn round at the fork, so that two rows of people do not use the same lane
            import walks;v,at=walks.short(w,(),cut=k)
            if v is None:bad.add(i);continue
            q['ways'][i]=w=v;q['movers']=[e if e[1]!=i else [*e[:2],s,*e[3:]] for e in q['movers'] for s in(at(e[2]) if e[1]==i else 0,) if s is not None]
        p=np.array(w['p'],float);m=len(p);M=[move(x,z,True) for x,_,z in p]
        if not any(v is not None for v in M):continue
        ok=np.array([v is not False for v in M]);a=np.array([[v[0],ground(v[0],v[1])+min(max(y-raw(x,z),0),.4),v[1]] if v else [x,y,z] for v,(x,y,z) in zip(M,p)])
        k=np.where(ok)[0]
        if len(k)<m: # a few steps where the old road meets the new one, or beside the bridge: straight across
            t=np.r_[k-m,k,k+m];a=np.stack([np.interp(np.arange(m),t,np.tile(a[k,c],3)) for c in range(3)],1)
            for _ in range(6):
                r=(np.roll(a,1,0)+2*a+np.roll(a,-1,0))/4;j=np.unique(np.concatenate([np.where(~ok)[0]+d for d in range(-4,5)])%m);a[j]=r[j]
        k=np.array([v is not None and v is not False and q_[0]<-1200 for v,q_ in zip(M,p)])
        if k.any(): # the new road to the west has sharper bends: a lane on the inside of one goes round it, not back and forth
            for _ in range(60):r=(np.roll(a,1,0)+2*a+np.roll(a,-1,0))/4;a[k]=r[k]
        g=np.hypot(*np.diff(a[:,[0,2]],axis=0,append=a[:1][:,[0,2]]).T)
        if g.max()>2.2: # a lane that crosses the strip from side to side: houses stand elsewhere there now, so those who walk on it turn round before
            import walks;k=np.array([v is not None for v in M]);v,at=walks.short(w,(),cut=np.any([np.roll(k,d) for d in range(-12,13)],0))
            if v is None:bad.add(i);continue
            q['ways'][i]=v;q['movers']=[e if e[1]!=i else [*e[:2],s,*e[3:]] for e in q['movers'] for s in(at(e[2]) if e[1]==i else 0,) if s is not None];continue
        n[2]+=1;u=np.r_[0,np.cumsum(g)];c=np.r_[a,a[:1]];t=np.arange(m)*u[-1]/m;w['p']=np.stack([np.interp(t,u,c[:,c_]) for c_ in range(3)],1).round(3).tolist();old=w['l'];w['l']=round(float(u[-1]),3) # even steps again
        for e in q.get('movers',()):
            if e[1]==i:e[2]=round(float(np.interp(e[2]/old*m,np.arange(m+1),u)),2)
    if bad:q['movers']=[m for m in q['movers'] if m[1] not in bad]
    q['things'],c=clear(q.get('things',()),q.get('ways',()));n[1]+=c
    for k in('gone',):q[k]=[(lambda m:[g[0],g[1]] if not m else [m[0],m[1]])(move(*g[:2])) for g in q.get(k,())]
    print('road moved: %d things and people, %d left out, %d ways, %d ways left out'%(*n,len(bad)));return lift(q)
if __name__=='__main__': # python3 unreal/moved.py OLD_terr.npz: adds what the ground has changed since that one (kept from $HANYANG_WORK/cy before city.sh) to lift.npz
    import sys;d=np.load(os.environ.get('HANYANG_WORK','work')+'/cy/terr.npz')['T']-np.load(sys.argv[1])['T'];f=HERE+'/lift.npz'
    if os.path.exists(f):z=np.load(f);d.ravel()[z['i']]+=z['h']/100.
    i=np.where(np.abs(d.ravel())>.015)[0];np.savez_compressed(f,i=i.astype(np.int32),h=np.round(d.ravel()[i]*100).astype(np.int16));print('levelled',len(i),'points,',os.path.getsize(f),'bytes')
