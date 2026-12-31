"""The main road to Hyehwamun runs west of the shrine Gyeongmogung, not through it as the first version had it (jongno/js/dongbu.js). What stood along
the old line now stands along the new one, and what was in the way there changes places with it. The two lines are the same as in dongbu.js."""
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
O=N=None;DECK=(1311.2,1318.,-82.4,-68.8,27.90) # the bridge of Jongno over the stream that was moved west: x, x, z, z, height of its stones
W_=20. # half the width of the strip
def init():
    global O,N,BED,_H,_W
    if O is None:
        from PIL import Image
        O,N,BED=map(Line,lines());a=np.asarray(Image.open(J+'data/height.png').convert('RGB')).astype(float);_H=(a[...,0]*256+a[...,1])*.04-20;_W=json.load(open(J+'data/world.json'))
def ground(x,z):return DECK[4] if on(x,z) else raw(x,z)
def raw(x,z):
    u=(x-_W['x0'])/4;v=(z-_W['z0'])/4;i,j=int(u),int(v);f,g=u-i,v-j;h=_H;return (h[j,i]*(1-f)+h[j,i+1]*f)*(1-g)+(h[j+1,i]*(1-f)+h[j+1,i+1]*f)*g
def on(x,z):return DECK[0]<x<DECK[1] and DECK[2]<z<DECK[3]
def move(x,z): # new place and turn, or None where nothing changes, False where it must go
    init()
    if 1300<x<1395 and -330<z<14 and not on(x,z) and BED.of(x,z)[2]<3.3:return False # in the water
    if on(x,z):return x,z,0.
    if not(1180<x<1640 and -1700<z<-440):return None
    a=O.of(x,z);b=N.of(x,z)
    if min(a[2],b[2])>W_ or not 0<a[0]<1 or not 0<b[0]<1:return None
    A,B,q=(O,N,a) if a[2]<=b[2] else (N,O,b)
    if A is N and abs(q[1])<9.:return False
    X=B.at(q[0],q[1]);Y=A.at(q[0],q[1]);return X[0],X[1],X[2]-Y[2]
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
        P=[];hit=0
        for x,y,z in w['p']:
            m=move(x,z)
            if m is False:hit=2;break
            if m:hit=max(hit,1);P.append([m[0],ground(m[0],m[1])+min(max(y-raw(x,z),0),.4),m[1]])
            else:P.append([x,y,z])
        if not hit:continue
        if hit==2:bad.add(i);continue
        a=np.array(P);g=np.hypot(*np.diff(a[:,[0,2]],axis=0,append=a[:1][:,[0,2]]).T)
        if g.max()>2.2:bad.add(i);continue
        n[2]+=1;w['p']=a.round(3).tolist();w['l']=round(float(g.sum()),3)
    if bad:q['movers']=[m for m in q['movers'] if m[1] not in bad]
    for k in('gone',):q[k]=[(lambda m:[g[0],g[1]] if not m else [m[0],m[1]])(move(*g[:2])) for g in q.get(k,())]
    print('road moved: %d things and people, %d left out, %d ways, %d ways left out'%(*n,len(bad)));return q
