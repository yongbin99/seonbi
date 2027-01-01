import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# people, step 1: body, motion and garment shells -> $S/h/<name>.pkl (input for hsim.py)
import sys,os,math,pickle,time;sys.path.insert(0,ROOT+'/tools')
import numpy as np
from mh import *
import heads as HD
from heads import mac,E_,Mesh as PM
from people import normals as nrm
from scipy.spatial import cKDTree
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
OUT=WORK+'/h/';PI=math.pi;NB=13380
BF=FV[(FV<NB).all(1)];BT=tris(BF);WB=W[:NB]
Rx=lambda d:rot([1,0,0],math.radians(d));Ry=lambda d:rot([0,1,0],math.radians(d));Rz=lambda d:rot([0,0,1],math.radians(d))
tab=lambda A,t:np.interp((t%1)*len(A),np.arange(len(A)+1),list(A)+[A[0]])
HIP=[25,23,15,6,-3,-9,-4,12,24,28];KNE=[6,14,16,11,7,10,34,56,42,13];ANK=[0,-5,1,6,9,8,-14,-6,0,1];TOE=[0,0,0,0,-6,-24,-20,0,0,0]
def leg(aim,s,h,k,a,out=.045):
    m=1 if s=='L' else -1;h,k,a=[math.radians(q) for q in(h,k,a)];aim['thi'+s]=(m*out,-math.cos(h),math.sin(h));aim['shi'+s]=(m*.02,-math.cos(h-k),math.sin(h-k));p=h-k+a;f=np.array([m*.14,-.40,.9]);c,sn=math.cos(p),math.sin(p);aim['foo'+s]=(f[0],f[1]*c+f[2]*sn,-f[1]*sn+f[2]*c)
def arm(aim,s,up,fo,ha,tw=0,tf=0):
    m=1 if s=='L' else -1;aim['arm'+s]=(up[0]*m,up[1],up[2]);aim['for'+s]=(fo[0]*m,fo[1],fo[2],math.radians(tf)*m);aim['han'+s]=(ha[0]*m,ha[1],ha[2],math.radians(tw)*m)
APOSE=lambda w=0:(lambda a:([arm(a,s,*(((.62,-.78,.03),(.60,-.79,.10),(.55,-.82,.12)) if not w else ((.90,-.43,.03),(.89,-.44,.10),(.86,-.49,.12)))) for s in 'LR'],[leg(a,s,0,0,0,.10) for s in 'LR'],a)[-1])({})
import json as _j
GAIT=_j.load(open(ROOT+'/blend/gait.json'))
def motion(kind,t,o):
    """pose at time t in 0..1 of the loop -> aim, local"""
    a={};l={};C=lambda k=1,p=0:math.cos(2*PI*(k*t+p));Sn=lambda k=1,p=0:math.sin(2*PI*(k*t+p))
    if kind=='walk':
        am=o.get('am',1.);kk=o.get('knee',1.)
        for s,u in(('L',t),('R',t+.5)):g_=GAIT[o['gait']];leg(a,s,tab(g_['hip'],u),tab(g_['knee'],u),tab(g_['ank'],u),.035)
        for s,u in(('L',t),('R',t+.5)):
            w=-math.cos(2*PI*(u-.02))*o.get('swing',17);q=math.radians(w);f=math.radians(w+13+5*math.sin(q))
            if o.get('hold')!=s and o.get('hold')!='B':arm(a,s,(.20,-math.cos(q),math.sin(q)-.02),(.02,-math.cos(f),math.sin(f)),(-.06,-math.cos(f),math.sin(f)+.05),34,-18)
        l['root']=Ry(-C()*5*am)@Rz(Sn()*1.8);l['spine03']=Ry(C()*4*am)@Rz(-Sn()*1.4);l['spine01']=Ry(C()*4*am)@Rx(2);l['neck02']=Ry(-C()*3*am);l['head']=Rx(-1.5)
    elif kind=='stand':
        sw=Sn();k=o.get('lean',1.6)
        for s in 'LR':m=1 if s=='L' else -1;leg(a,s,2-m*sw*1.0,3+(4 if m*sw<0 else 0)*abs(sw),1,.06+.0*m)
        l['root']=Rz(-sw*k);l['spine03']=Rz(sw*k*.9);l['spine01']=Rx(1.0*Sn(4));l['neck02']=Ry(9*Sn(1,.1)+7*Sn(2,.3));l['head']=Rx(-1+3*Sn(2,.55))
        for s in 'LR':arm(a,s,(.20,-.98,.02+.01*sw),(.04,-.97,.22+.01*Sn(4)),(-.05,-.96,.22),32,-18)
    elif kind=='wash': # squatting at the water, beating cloth with a paddle, two strokes in a loop
        g=(1-C(2))/2;g=g*g*(3-2*g)
        for s in 'LR':m=1 if s=='L' else -1;a['thi'+s]=(m*.34,.24,.90);a['shi'+s]=(-m*.05,-.86,-.50);a['foo'+s]=(m*.22,-.30,.93)
        l['root']=Rx(24-3*g);l['spine03']=Rx(9-3*g)@Ry(-6*g);l['spine01']=Rx(9-4*g)@Ry(-5*g);l['neck02']=Rx(-6)@Ry(4*Sn());l['head']=Rx(-9+3*Sn(1,.2))
        arm(a,'L',(.10,-.80,.59+.02*Sn(2)),(-.22,-.80,.56),(-.25,-.62,.74),88,35);arm(a,'R',(.20,-.72+.42*g,.66+.10*g),(-.20,-.55+1.05*g,.81),(-.14,-.48+1.35*g,.87),78,30)
    elif kind=='squat': # squatting flat-footed before the goods, one arm over the knee, the other hand reaching out twice in a loop
        g=(1-C(2))/2;g=g*g*(3-2*g)
        for s in 'LR':m=1 if s=='L' else -1;a['thi'+s]=(m*.42,.10,.90);a['shi'+s]=(m*.02,-.93,-.36);a['foo'+s]=(m*.30,-.36,.88)
        l['root']=Rx(20+3*g);l['spine03']=Rx(9+3*g)@Ry(4*g);l['spine01']=Rx(8+3*g)@Ry(3*g);l['neck02']=Rx(-8)@Ry(8*Sn(1,.1));l['head']=Rx(-6+5*Sn(1,.3))
        arm(a,'L',(.30,-.60,.74),(-.42,-.30,.86),(-.30,-.72,.62),60,10);arm(a,'R',(.20,-.66+.10*g,.70+.06*g),(-.16,-.52+.16*g,.84),(-.12,-.62+.10*g,.78),50-20*g,10)
    elif kind=='chair': # on a high seat, feet side by side on the rest
        for s in 'LR':m=1 if s=='L' else -1;a['thi'+s]=(m*.24,-.10,.96);a['shi'+s]=(m*.03,-.98,.16);a['foo'+s]=(m*.20,-.34,.92)
        l['spine03']=Rx(2+.8*Sn());l['spine01']=Rx(2+.6*Sn(4));l['neck02']=Ry(9*Sn(1,.1)+6*Sn(2,.4));l['head']=Rx(-1+3*Sn(2,.2))
    elif kind=='ride': # astride a small horse
        for s in 'LR':m=1 if s=='L' else -1;a['thi'+s]=(m*.60,-.50,.62);a['shi'+s]=(m*.06,-.98,-.10);a['foo'+s]=(m*.24,-.16,.95)
        l['spine03']=Rx(3+.8*Sn(2));l['spine01']=Rx(2+.8*Sn(2,.2));l['neck02']=Ry(8*Sn(1,.1));l['head']=Rx(-1+2*Sn(2,.3))
    elif kind=='kneel': # sitting on the heels before a gate, bent forward
        for s in 'LR':m=1 if s=='L' else -1;a['thi'+s]=(m*.26,-.24,.93);a['shi'+s]=(-m*.10,-.06,-.99);a['foo'+s]=(-m*.05,-.20,-.97)
        l['root']=Rx(10+2*Sn());l['spine03']=Rx(12+2*Sn());l['spine01']=Rx(8+Sn(4));l['neck02']=Rx(4)@Ry(5*Sn(1,.1));l['head']=Rx(4+5*Sn(1,.3))
    elif kind=='bow': # bent from the hips while someone of rank goes by
        g=.5+.5*Sn()
        for s in 'LR':leg(a,s,5,4,1,.05)
        l['root']=Rx(34+4*g);l['spine03']=Rx(10+2*g);l['spine01']=Rx(8+g);l['neck02']=Rx(4)@Ry(4*Sn(1,.1));l['head']=Rx(6)
    else: # seated cross-legged on the floor
        for s,f in(('L',1),('R',0)):m=1 if s=='L' else -1;a['thi'+s]=(m*.80,-.10,.60);a['shi'+s]=(-m*.93,-.10,.12+.10*f);a['foo'+s]=(-m*.5,-.55,.45)
        l['spine03']=Rx(5+1.2*Sn());l['spine01']=Rx(4+.8*Sn(4));l['neck02']=Ry(12*Sn(1,.1)+8*Sn(2,.4))@Rx(6);l['head']=Rx(5+4*Sn(2,.2))
    H={'read':((.30,-.90,.24),(-.30,.05,.95),(-.18,.10,.97),-50,-50),'hold':((.26,-.93,.14),(-.08,.02,.99),(-.06,.06,.99),0,0),'belly':((.34,-.90,.10),(-.72,-.22,.62),(-.90,-.10,.40),0,-10),'lap':((.36,-.88,.20),(-.40,-.42,.80),(-.55,-.35,.70),20,0),'up':((.80,.42,.24),(-.44,.88,-.02),(-.70,.68,-.05),0,0),'strap':((.16,-.95,.02),(-.20,.80,.56),(-.30,.90,.10),0,0),'cane':((.24,-.90,.34),(.02,-.35,.93),(0,-.35,.93),0,0),'pole':((.26,-.96,-.02),(.04,-.99,.10),(0,-.99,.06),70,-10),'lead':((.46,-.76,-.42),(.16,-.42,-.88),(.05,-.35,-.93),20,0),'offer':((.24,-.72,.62),(-.34,.10,.93),(-.30,.02,.95),-70,-30),'clasp':((.30,-.93,.18),(-.62,-.62,.48),(-.80,-.52,.30),0,-10),'rein':((.26,-.90,.28),(-.34,-.12,.93),(-.30,-.16,.94),40,-10),'back':((.22,-.90,-.32),(-.62,-.66,-.30),(-.85,-.45,-.15),0,40)}
    for s in 'LR':
        k=o.get('arm'+s)
        if k in H:
            u,f,h,tw,tf=H[k];w=.03*Sn(1,.2 if s=='L' else .6);u=(u[0],u[1],u[2]+w);f=(f[0],f[1]+w,f[2]);arm(a,s,u,f,h,tw,tf)
        if k=='bowl':arm(a,s,(.24,-.90,.36+.02*Sn(1)),(-.50,.36,.79),(-.42,.18,.89),-95,-45)
        if k=='carry':arm(a,s,(.26,-.86,-.42),(-.50,-.78,-.38),(-.80,-.55,-.22),30,40)
        if k=='spoon': # from the bowl to the mouth, twice in a loop
            g=(1-C(2))/2;g=g*g*(3-2*g);u=(.30+.06*g,-.90+.16*g,.32+.18*g);f=(-.40-.10*g,.20+.62*g,.86-.40*g);arm(a,s,u,f,(-.62-.10*g,.02+.36*g,.70-.10*g),30,10)
        if k=='talk': # an open hand that rises and turns while speaking
            g=(1-C(2))/2*(.55+.45*Sn(1));g=max(g,0);u=(.26,-.94,.16+.22*g);f=(-.10+.25*g,-.42+.62*g,.86);arm(a,s,u,f,(f[0]-.05,f[1]+.10,f[2]),-55*g+10,-30*g)
    if o.get('bend'):l['spine03']=Rx(o['bend'])@l['spine03'];l['spine01']=Rx(o['bend']*.5)@l['spine01'];l['neck02']=Rx(-o['bend'])@l['neck02'] # leaning under a load
    return a,l
# loads on the head (hfin.py), in head measures: where the hand takes hold (from the middle, height), slope of the wall, knuckles from there outward and up (metres)
HOLD=dict(basket=(.2258,.304,.30,.035,.024),bundle=(.196,.288,.0,.024,.006),jar=(.166,.318,.0,.022,.006),greens=(.166,.318,.0,.022,.006))
def grip(v,a,l,curl,hs,load,s='R',phi=14):
    r0,y0,slope,g0,g1=HOLD[load]
    # the hand holds the rim of the basket on the head, wherever the head goes: arm by two-bone reach, palm turned to the basket
    m=1 if s=='L' else -1;I={q:i for i,q in enumerate(BONES)};_,G,P=pose(v,a,l,curl);J=red(G,P);H=G[BI['head']];U,E,K=J[I['arm'+s]],J[I['for'+s]],J[I['han'+s]];f=P[BI['finger3-1.'+s]];l1,l2,lh=np.linalg.norm(E-U),np.linalg.norm(K-E),np.linalg.norm(f-K);phi=math.radians(phi)
    e=np.array([m*math.cos(phi),0,math.sin(phi)]);d=np.array([0,1.,0])+slope*e;d/=np.linalg.norm(d);rim=np.array([0,y0,-.006])*hs+e*r0*hs+[0,-.004,0]
    n=e-d*(e@d);n/=np.linalg.norm(n);W_=J[4]+H@(rim+n*g0-d*(lh-g1));d,n=H@d,H@n;q=W_-U;D=min(np.linalg.norm(q),(l1+l2)*.995);q/=np.linalg.norm(q);x=(l1*l1-l2*l2+D*D)/(2*D);pole=np.array([m*1.,-.25,.45]);pole-=q*(pole@q);pole/=np.linalg.norm(pole);el=U+q*x+pole*math.sqrt(max(l1*l1-x*x,0))
    u=(el-U)/l1;o=W_-el;o/=np.linalg.norm(o)
    def need(tf): # turn of the hand about itself that brings the palm to the basket
        a['arm'+s]=tuple(u);a['for'+s]=(*o,tf);a['han'+s]=tuple(d);_,g,_p=pose(v,a,l,curl);w=g[BI['wrist.'+s]]@PALM(np.array([joint(v,b['name']) for b in BN]),s);w-=d*(w@d);w/=np.linalg.norm(w);return math.atan2(np.cross(w,-n)@d,w@-n)
    t=need(0.);tf=.62*t;tw=need(tf);a['for'+s]=(*o,tf);a['han'+s]=(*d,tw);return a
PALMS=dict(strap=(.45,.1,-.9),washL=(.2,-1,-.2),washR=(.7,-.7,0),squat=(.35,-.9,-.1),lap=(0,-1,0),spoon=(.3,-.35,-.9),bowl=(.25,1,0)) # where the palm looks (inward, up, forward), by what the arm does
def fist(v,a,l,curl,s,to): # turn of the hand and forearm so that the palm looks towards `to`
    d=np.array(a['han'+s][:3],float);d/=np.linalg.norm(d);n=np.array(to,float);n-=d*(n@d);n/=np.linalg.norm(n);o=a['for'+s][:3];jv=np.array([joint(v,b['name']) for b in BN])
    def need(tf):a['for'+s]=(*o,tf);a['han'+s]=tuple(d);_,g,_p=pose(v,a,l,curl);w=g[BI['wrist.'+s]]@PALM(jv,s);w-=d*(w@d);w/=np.linalg.norm(w);return math.atan2(np.cross(w,n)@d,w@n)
    tf=.6*need(0.);tw=need(tf);a['for'+s]=(*o,tf);a['han'+s]=(*d,tw)
def pray(v,a,l,curl,s,k): # palm to palm before the breast, fingers up
    m=1 if s=='L' else -1;I={q:i for i,q in enumerate(BONES)};_,G,P=pose(v,a,l,curl);J=red(G,P);U,E,K=J[I['arm'+s]],J[I['for'+s]],J[I['han'+s]];l1,l2=np.linalg.norm(E-U),np.linalg.norm(K-E);N=J[3]
    W_=np.array([N[0]+m*.031*k,N[1]-.235*k,N[2]+.235*k]);q=W_-U;D=min(np.linalg.norm(q),(l1+l2)*.995);q/=np.linalg.norm(q);x=(l1*l1-l2*l2+D*D)/(2*D);pole=np.array([m*1.,-.75,-.1]);pole-=q*(pole@q);pole/=np.linalg.norm(pole);el=U+q*x+pole*math.sqrt(max(l1*l1-x*x,0));u=(el-U)/l1;o=W_-el;o/=np.linalg.norm(o)
    a['arm'+s]=tuple(u);a['for'+s]=(*o,0.);d=np.array([-m*.075,.95,.30]);a['han'+s]=(*(d/np.linalg.norm(d)),0.);fist(v,a,l,curl,s,(-m,0,.05))
def hands(sp,v,a,l): # changes of the pose that depend on what is carried
    for s in 'LR':
        k=sp.get('mopt',{}).get('arm'+s) or (sp['mo'] if sp['mo'] in('wash','squat') else '');q=PALMS.get(k+s,PALMS.get(k))
        if k=='pray':pray(v,a,l,sp.get('curl',(26,34,24)),s,sp['ht']/(1.64 if sp['sex']!='F' else 1.56))
        if q:fist(v,a,l,sp.get('curl',(26,34,24)),s,(q[0] if s=='R' else -q[0],q[1],q[2]))
    return grip(v,a,l,sp['curl'],sp['hs'],sp['load']) if sp.get('mopt',{}).get('armR')=='up' and sp.get('load') else a
def lbs(pts,Wp,G0,P0,G,P):
    R=np.einsum('bij,bkj->bik',G,G0);t=P-np.einsum('bij,bj->bi',R,P0);A=np.einsum('vb,bij->vij',Wp,R);return np.einsum('vij,vj->vi',A,pts)+Wp@t
def near(T,Wv,p,k=5):
    d,i=T.query(p,k=k);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);return np.einsum('ij,ijk->ik',w,Wv[i])
# ---- shells from distance fields
def field(pts_fn,lo,hi,h):
    ax=[np.arange(l,u+h,h) for l,u in zip(lo,hi)];g=np.stack(np.meshgrid(*ax,indexing='ij'),-1);sh=g.shape[:3];return pts_fn(g.reshape(-1,3)).reshape(sh),lo
def clip(v,t,f): # keep f>0, cut the crossing triangles cleanly; f per vertex
    s=f>0;n=s[t].sum(1);T=[t[n==3]];E={};V=list(v);
    def cut(a,b):
        k=(min(a,b),max(a,b))
        if k not in E:q=f[a]/(f[a]-f[b]);E[k]=len(V);V.append(v[a]+(v[b]-v[a])*q)
        return E[k]
    for tr in t[(n==1)|(n==2)]:
        q=s[tr]
        if q.sum()==1:i=int(np.argmax(q));a,b,c=tr[i],tr[(i+1)%3],tr[(i+2)%3];T.append([[a,cut(a,b),cut(a,c)]])
        else:i=int(np.argmin(q));a,b,c=tr[i],tr[(i+1)%3],tr[(i+2)%3];x,y=cut(a,b),cut(a,c);T.append([[x,b,c],[x,c,y]])
    T=np.concatenate(T).astype(int);V=np.array(V);e=set(E.values());u,i=np.unique(T,return_inverse=True);return V[u],i.reshape(-1,3),np.isin(u,list(e))
def weld(v,t,eps): # collapse slivers left by the cut
    for _ in range(4):
        e=np.unique(np.sort(np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1),axis=0);l=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1);o=np.argsort(l);mp=np.arange(len(v));used=np.zeros(len(v),bool);c=0
        for k in o:
            if l[k]>eps:break
            a,b=e[k]
            if used[a] or used[b]:continue
            used[a]=used[b]=1;mp[b]=a;c+=1
        t=mp[t];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,2]!=t[:,0])]
        if not c:break
    u,i=np.unique(t,return_inverse=True);return v[u],i.reshape(-1,3)
def rimsmooth(v,t,k=5): # straighten the cut edges
    e=np.sort(np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1);u,c=np.unique(e,axis=0,return_counts=True);b=u[c==1];v=v.copy();n=np.zeros(len(v));np.add.at(n,b.ravel(),1);m=n==2
    for _ in range(k):
        a=np.zeros_like(v);np.add.at(a,b[:,0],v[b[:,1]]);np.add.at(a,b[:,1],v[b[:,0]]);v[m]=v[m]*.5+a[m]/2*.5
    return v
def lap(v,t,k,lam=.5,fix=None):
    import scipy.sparse as sp;n=len(v);i=np.r_[t[:,0],t[:,1],t[:,2],t[:,1],t[:,2],t[:,0]];j=np.r_[t[:,1],t[:,2],t[:,0],t[:,0],t[:,1],t[:,2]];A=sp.coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)).tocsr();A.data[:]=1;d=np.asarray(A.sum(1)).ravel()
    for _ in range(k):
        y=v+lam*(A@v/d[:,None]-v)
        if fix is not None:y[fix]=v[fix]
        v=y
    return v
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ell(p,c,rx,rz):x=p[:,0]-c[0];z=p[:,2]-c[1];return (np.sqrt((x/rx)**2+(z/rz)**2+1e-9)-1)*np.minimum(rx,rz)
class Person: pass
def make(sp):
    P_=Person();P_.sp=sp;sx=sp['sex'];w=dict(sp['w']);v=shape({**w,**E_});b=v[:NB];s=sp['ht']/(b[:,1].max()-b[:,1].min());v=v*s;v[:,1]-=v[:NB,1].min()
    curl=sp.get('curl',(26,34,24));x,G,P=pose(v,APOSE(sp['top']['hem']>0),{},curl);dy=-x[:NB,1].min();x[:,1]+=dy;P=P+[0,dy,0];J=red(G,P);P_.x=x;P_.G=G;P_.P=P;P_.J=J;P_.v=v;sp['hs']=(x[:NB,1].max()-J[4][1])/.158
    # frames of the loop
    N=sp['frames'];F=[];mo=sp['mo'];opt=sp.get('mopt',{})
    for f in range(N):
        a,l=motion(mo,f/N,opt);a=hands(sp,v,a,l);y,g,p=pose(v,a,l,sp.get('curl',(26,34,24)));low=y[:NB,1].min() if mo!='sit' else y[:NB][(W21[:NB,0]+W21[:NB,13]+W21[:NB,14])>.6][:,1].min()-.03;off=np.array([0,-low,0]);F.append((y[:NB]+off,g,p+off))
    P_.stride=0.
    if mo=='walk': # small fore-and-aft shifts so the planted foot does not slide
        B=np.array([q[0] for q in F]);v_=np.zeros(N);wt=np.zeros(N)
        for c in(17,18):
            m=np.where((W21[:NB,c]+W21[:NB,c+2]>.6)&(x[:NB,1]<.03))[0]
            for f in range(N):y0,y1=B[f,m,1],B[(f+1)%N,m,1];q=(y0<.007)&(y1<.007);n_=q.sum();v_[f]+=-(B[(f+1)%N,m,2]-B[f,m,2])[q].sum();wt[f]+=n_
        raw=v_/np.maximum(wt,1);raw=np.where(wt>8,raw,np.median(raw));raw=np.clip(raw,np.median(raw)*.75,np.median(raw)*1.25);sm=raw.copy()
        for _ in range(1):sm=(np.roll(sm,1)+2*sm+np.roll(sm,-1))/4
        P_.stride=float(sm.sum());o=np.r_[0,np.cumsum(sm-sm.mean())][:N];F=[(q[0]+[0,0,o[f]],q[1],q[2]+[0,0,o[f]]) for f,q in enumerate(F)];print('stride %.3f shift mm %.0f speed mm/frame %.0f..%.0f'%(P_.stride,np.ptp(o)*1e3,raw.min()*1e3,raw.max()*1e3),flush=True)
    P_.F=F;P_.k=sp['ht']/(1.64 if sx!='F' else 1.56);return P_
def shells(P_,h=.0105):
    sp=P_.sp;x=P_.x;J=P_.J;k=P_.k;b=x[:NB];n=nrm(b,BT);G_={};fem=sp['sex']=='F';I={q:i for i,q in enumerate(BONES)}
    # dense body samples for the distance field
    S=[b];Nn=[n];r=np.random.default_rng(1)
    for _ in range(5):q=r.dirichlet([1,1,1],len(BT));S.append(np.einsum('ij,ijk->ik',q,b[BT]));Nn.append(np.einsum('ij,ijk->ik',q,n[BT]))
    S=np.concatenate(S);Nn=np.concatenate(Nn);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9;Ws=W21[:NB];sel=(Ws[:,[0,1,2,3,5,6,7,8]].sum(1)>.5);tors=cKDTree(S);
    def body(p):d,i=tors.query(p,k=4);q=np.einsum('ijk,ijk->ij',p[:,None]-S[i],Nn[i]);return np.where(q.mean(1)>0,1,-1)*np.sqrt((d**2).mean(1))
    neck=J[3];sh=J[I['armL']];hip=J[13][1];top=neck[1]+.10
    ch=b[(np.abs(b[:,1]-(sh[1]-.13*k))<.02)&(Ws[:,[1,2]].sum(1)>.6)];crx,cz0,cz1=np.abs(ch[:,0]).max(),ch[:,2].min(),ch[:,2].max();wz=(cz0+cz1)/2;crz=(cz1-cz0)/2
    o=sp['top'];hem=o['hem']*k if o['hem']>0 else sh[1]+o['hem']*k;fl=o.get('flare',.02);ea=o.get('ease',.022)
    def sleeve(p,s):
        a,f,ha=J[I['arm'+s]],J[I['for'+s]],J[I['han'+s]];d=ha-a;L=np.linalg.norm(d);d/=L;q=p-a;u=q@d;c=q-u[:,None]*d;up=np.array([0,1.,0]);up-=d*(up@d);up/=np.linalg.norm(up);fr=np.cross(d,up);bb=c@up;aa=c@fr;t=np.clip(u/L,0,1.2);top_=np.interp(t,[0,.5,1.1],[.062,.052,.042])*k+ea*.5;dn=np.interp(t,*o['bag'])*k;rb=(top_+dn)/2;cy=(top_-dn)/2;ra=np.interp(t,[0,.5,1.1],[.075,.056,.046])*k+ea*.6
        e=(np.sqrt((aa/ra)**2+((bb-cy)/rb)**2+1e-9)-1)*np.minimum(ra,rb);return np.maximum(e,-u-.02),u/L
    def F_top(p):
        d=body(p)-ea;y=p[:,1];t=np.clip((sh[1]-.10*k-y)/(sh[1]-.10*k-hem),0,1);g=fl*t**o.get('fp',1.2);e=ell(p,(0,wz+o.get('fz',0)*t),crx+ea+g,crz+ea+.01+g*.9);e=np.maximum(e,y-(sh[1]-.055*k))
        m=smin(d,e,.03)
        for s in 'LR':q,u=sleeve(p,s);m=smin(m,q,.035)
        return m
    ha=np.abs(J[I['hanL']]);lo=np.array([-ha[0]-.18,min(hem,ha[1]-.30)-.06,-.42 if hem>.5 else -.62]);hi=np.array([ha[0]+.18,top+.05,.42 if hem>.5 else .62]);D,_=field(F_top,lo,hi,h);D=ndi.gaussian_filter(D,.8);v,t,_,_=marching_cubes(D,0);v=v*h+lo;t=t[:,::-1] if ((v[t].mean(1)-[0,1,0])*np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])).sum()<0 else t;v=lap(v,t,3)
    # openings: neck, cuffs, hem
    vb=neck[1]-o.get('v',.135)*k;P_.vb=vb;nt=neck[1]+.050*k
    def opening(p):
        y,z,xx=p[:,1],p[:,2],p[:,0];w_=np.clip((y-vb)/(nt-vb),0,1.6);fr=.068*k*w_**.80-np.abs(xx+.006);front=np.where(y>vb,fr,-np.hypot(xx+.006,y-vb));bk=np.minimum(y-(neck[1]+.018*k),.075*k-np.abs(xx));m=np.clip((z-neck[2]+.0)/.05+.5,0,1);return front*m+bk*(1-m)
    v,t,c0=clip(v,t,-opening(v)+0);v,t,_=clip(v,t,neck[1]+.034*k-v[:,1])
    for s in 'LR':
        a,ha=J[I['arm'+s]],J[I['han'+s]];d=ha-a;L=np.linalg.norm(d);d/=L;u=(v-a)@d/L;up=np.array([0,1.,0]);up-=d*(up@d);up/=np.linalg.norm(up);arm_=(np.abs(v[:,0])>.24*k)&((v-a)@up>-.36*k);f=np.where(arm_&(np.sign(v[:,0])==(1 if s=='L' else -1)),o.get('cuff',.98)-u,1.);v,t,_=clip(v,t,f)
    hx=np.abs(v[:,0])<max(.36*k,ha[0]*.62) if hem>.6*k else np.ones(len(v),bool);arm_u=np.maximum((v-J[I['armL']])@(lambda d:d/np.linalg.norm(d))(J[I['hanL']]-J[I['armL']]),(v-J[I['armR']])@(lambda d:d/np.linalg.norm(d))(J[I['hanR']]-J[I['armR']]))
    tor=np.sqrt((v[:,0]/(crx+fl+.10))**2+((v[:,2]-wz)/.7)**2)<1;f=np.where(tor|(hem<.6*k),v[:,1]-hem,1.);v,t,_=clip(v,t,f)
    # keep the biggest piece only
    import scipy.sparse as sps,scipy.sparse.csgraph as cg
    def big(v,t):A=sps.coo_matrix((np.ones(len(t)*3),(t.ravel(),np.roll(t,1,1).ravel())),shape=(len(v),)*2);_,l=cg.connected_components(A,False);q=np.bincount(l).argmax();t=t[l[t[:,0]]==q];u,i=np.unique(t,return_inverse=True);return v[u],i.reshape(-1,3)
    v,t=weld(v,t,h*.42);v,t=big(v,t);v=rimsmooth(v,t);G_['top']=dict(v=v,t=t,neck=np.abs(opening(v))<.004,op=opening)
    # chart coordinates for the weave
    un=[];
    for s in 'LR':a,ha_=J[I['arm'+s]],J[I['han'+s]];d=ha_-a;L=np.linalg.norm(d);d/=L;u=(v-a)@d;c=(v-a)-u[:,None]*d;up=np.array([0,1.,0]);up-=d*(up@d);up/=np.linalg.norm(up);fr=np.cross(d,up);un.append((u,np.arctan2(c@up,c@fr)))
    G_['top']['arm']=un;G_['top']['cz']=wz
    # trousers
    if sp.get('pants'):
        e=sp['pants'];kn=J[15][1]
        def F_p(p):
            d=body(p)-.012;m=d
            for q,(a_,m_) in enumerate(((13,15),(14,16))):
                A_,K,Fo=J[a_],J[a_+2],J[a_+4];y=p[:,1];cx=np.interp(y,[Fo[1],K[1],A_[1]],[Fo[0],K[0],A_[0]]);cz=np.interp(y,[Fo[1],K[1],A_[1]],[Fo[2]-.012,K[2]-.01,A_[2]-.012]);r=np.interp(y,[.09,.16,.30,kn,hip-.10,hip,hip+.05],np.array([.062,.085,.105,.112,.112,.08,.02])*e*k);u=(np.sqrt((p[:,0]-cx)**2+(p[:,2]-cz)**2)-r);u=np.maximum(u,y-hip-.05);m=smin(m,u,.03)
            return m
        lo=np.array([-.36*k,.05,-.30]);hi=np.array([.36*k,hip+.20*k,.30]);D,_=field(F_p,lo,hi,h);D=ndi.gaussian_filter(D,.8);v,t,_,_=marching_cubes(D,0);v=v*h+lo;t=t[:,::-1] if ((v[t].mean(1)-[0,.6,0])*np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])).sum()<0 else t;v=lap(v,t,3);v,t,_=clip(v,t,v[:,1]-.095);v,t,_=clip(v,t,hip+.15*k-v[:,1]);v,t,_=clip(v,t,.31*k-np.abs(v[:,0]));v,t=weld(v,t,h*.42);v,t=big(v,t);v=rimsmooth(v,t);G_['pants']=dict(v=v,t=t)
    if 'skirt' in sp: # pleated wrap skirt from the chest to the ankle
        q=sp['skirt'];tp=sh[1]-.115*k;bt=q.get('hem',.045);Nn_=int(3.0*k/h/1.25);M=int((tp-bt)/h/1.15);th=np.arange(Nn_)/Nn_*2*PI;V=[];rg=np.random.default_rng(4);ph=np.cumsum(rg.uniform(.7,1.3,Nn_));ph=ph/ph[-1]*2*PI*q.get('pl',46)
        cc=b[(np.abs(b[:,1]-tp)<.02)&(Ws[:,[1,2]].sum(1)>.6)]
        for j in range(M+1):
            f=j/M;y=tp+(bt-tp)*f;r0=np.interp(f,[0,.10,.35,1],[0,.012,.075,.20])*k;rx=np.interp(f,[0,.35,1],[crx+.018,.20*k,.17*k])+r0;rz=np.interp(f,[0,.35,1],[crz+.022,.165*k,.15*k])+r0;a=np.interp(f,[0,.06,.4,1],[.003,.010,.018,.026])*np.sin(ph);V.append(np.c_[(rx+a)*np.sin(th),np.full(Nn_,y),wz-.005+(rz+a)*np.cos(th)])
        v=np.concatenate(V);ix=lambda j,i:j*Nn_+i%Nn_;t=np.array([z for j in range(M) for i in range(Nn_) for z in((ix(j,i),ix(j+1,i),ix(j+1,i+1)),(ix(j,i),ix(j+1,i+1),ix(j,i+1)))]);G_['skirt']=dict(v=v,t=t,N=Nn_,M=M,circ=3.0*k,len=tp-bt)
    P_.g=G_;P_.col=dict(crx=crx,crz=crz,wz=wz,hip=hip,sh=sh,hem=hem,top=tp if 'skirt' in sp else 0);return P_
def rehand(nm): # bend the hands anew on a person whose cloth is already simulated: the arms, the walk and the clothes stay as they are
    f_=OUT+nm+'.pkl';P=pickle.load(open(f_,'rb'));sp=P['sp'];c=sp.get('curl',(26,34,24));v=P['v'];x,G,p=pose(v,APOSE(sp['top']['hem']>0),{},c);dy=P['P'][0]-p[0];P['x']=x+dy;P['G']=G;P['P']=p+dy;F=[]
    for f,(b,g0,p0) in enumerate(P['F']):a,l=motion(sp['mo'],f/len(P['F']),sp.get('mopt',{}));a=hands(sp,v,a,l);y,g,p=pose(v,a,l,c);o=p0[0]-p[0];F.append((y[:NB]+o,g,p+o))
    d=max(np.abs(q[2][:len(BN)]-r[2])[[BI['wrist.L'],BI['wrist.R'],BI['head']]].max() for q,r in zip(F,P['F']));P['F']=F;pickle.dump(P,open(f_,'wb'));print(nm,'wrists and head moved by at most %.1f mm'%(d*1e3),flush=True)
if __name__=='__main__':
    from hspec import SPEC
    if sys.argv[1]=='hands':[rehand(n) for n in sys.argv[2:]];sys.exit()
    for nm in sys.argv[1:]:
        t0=time.time();P_=shells(make(SPEC[nm]),.0135 if SPEC[nm]['top']['hem']>0 else .0105);pickle.dump(P_.__dict__|{'g':{k:{q:z for q,z in v.items() if q!='op'} for k,v in P_.g.items()}},open(OUT+nm+'.pkl','wb'));print(nm,{k:(len(v['v']),len(v['t'])) for k,v in P_.g.items()},round(time.time()-t0,1))
