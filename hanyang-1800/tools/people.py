# v2 people: poses MakeHuman bodies, drapes hanbok on them, adds hair, beards, collars; writes jongno/data/people.bin
import sys,os,json,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mh import *
from cloth import *
from scipy.spatial import cKDTree
import fast_simplification as fs
PI=math.pi;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));hyp=math.hypot
MC='macrodetails/'
BODY={'M':{MC+'asian-male-young':1,MC+'universal-male-young-minmuscle-averageweight':.35},'F':{MC+'asian-female-young':1,MC+'universal-female-young-averagemuscle-averageweight':1},'C':{MC+'asian-male-child':1,MC+'universal-male-child-averagemuscle-averageweight':1}}
HT={'M':1.64,'F':1.53,'C':1.18}
IDX={b:i for i,b in enumerate(BONES)}
def make_body(k):
    v=shape(BODY[k]);b=v[:13380];s=HT[k]/(b[:,1].max()-b[:,1].min());v=v*s;v[:,1]-=v[:13380,1].min();return v
D45=math.radians
ARMS={ # direction of upper arm / forearm / hand for the left side (x mirrored for right)
 'down':((.17,-.98,-.05),(.05,-.97,.22),(-.05,-.96,.26)),'front':((.30,-.93,.12),(-.70,-.10,.72),(-.92,.0,.35)),'lap':((.34,-.90,.18),(-.42,-.36,.84),(-.60,-.28,.72)),
 'read':((.30,-.90,.24),(-.30,.28,.90),(-.22,.45,.85)),'carry':((.24,-.95,.10),(-.12,-.08,.98),(-.10,.05,.98)),'hold':((.30,-.90,.20),(-.16,.02,.98),(-.12,.12,.98)),
 'downf':((.36,-.92,-.03),(.20,-.95,.20),(.06,-.96,.24)),'up':((.80,.42,.24),(-.44,.88,-.02),(-.70,.68,-.05)),'grap':((.30,-.62,.72),(-.14,-.25,.95),(-.2,-.2,.95)),'bowL':((.95,.10,.18),(.96,.14,.20),(.97,.1,.2)),'bowR':((.78,.12,-.42),(-.93,.16,.40),(-.95,.05,.3))}
CURL={'down':(16,24,14),'downf':(16,24,14),'front':(18,30,20),'lap':(16,26,16),'read':(34,46,30),'carry':(40,55,30),'hold':(62,78,45),'up':(20,30,18),'grap':(30,40,20),'bowL':(62,78,45),'bowR':(58,80,45)}
def arms_for(a):  # returns {L:style,R:style}
    return {'up':('up','downf'),'hold':('hold','down'),'bow':('bowR','bowL')}.get(a,(a,a))
def bind(v,arm='down',sit=0,fem=0):
    if fem and arm=='down':arm='downf'
    aim={};loc={};aL,aR=arms_for(arm)
    for s,st,m in(('L',aL,1),('R',aR,-1)):
        for b,d in zip(('arm','for','han'),ARMS[st]):aim[b+s]=(d[0]*m,d[1],d[2])
        if not sit:
            aim['thi'+s]=(m*(.03 if fem else .045),-1,.015);aim['shi'+s]=(m*.02,-1,-.035);aim['foo'+s]=(m*.13,-.42,.9)
        else:
            f=1 if s=='L' else 0;aim['thi'+s]=(m*.80,-.10,.60);aim['shi'+s]=(-m*.93,-.10,.12+.10*f if 1 else 0);aim['foo'+s]=(-m*.5,-.55,.45)
    if arm!='bow' and {aL,aR}&{'down','downf'}: # the palm of a hanging hand looks at the thigh
        P=pose(v,aim,loc,CURL['down'])[2]
        for s,st,m in(('L',aL,1),('R',aR,-1)):
            if st[:4]!='down':continue
            d=np.array(aim['han'+s],float);d/=np.linalg.norm(d);n=PALM(P,s);q=np.array([-m,0,-.45]);n-=d*(n@d);q-=d*(q@d);w=float(np.clip(math.atan2(np.cross(n,q)@d,n@q),-1.1,1.1));aim['for'+s]=(*aim['for'+s],.6*w);aim['han'+s]=(*aim['han'+s],.4*w)
    x,G,P=pose(v,aim,loc,CURL[aL]);
    if aL!=aR:
        y,G2,P2=pose(v,aim,loc,CURL[aR]);r=(W21[:,12]>.4);x[r]=y[r]
    J=red(G,P);b=x[:13380]
    if sit:
        low=b[(W21[:13380,0]+W21[:13380,13]+W21[:13380,14])>.6][:,1].min();dy=-low+.03   # seat on a cushion 3 cm thick
    else:dy=-b[:,1].min()
    x[:,1]+=dy;J[:,1]+=dy;return x,J,G
BF=FV[(FV<13380).all(1)]
def facesel(mask,mode='all'):return BF[getattr(mask[BF],mode)(1)]
class Mesh: # triangle soup with attributes
    K=('v','n','u','c','m','b','w')
    def __init__(s):s.p=[];
    def add(s,v,t,u,col=(1,1,1),mat=0,slot=0,W=None,rough=.85,aoc=None,n=None,two=0,bone=None,keep=0):
        N=len(v);n=normals(v,t) if n is None else n;c=np.broadcast_to(np.asarray(col,float),(N,3)).copy();a=np.ones(N) if aoc is None else aoc
        if W is None:W=np.zeros((N,21));W[:,IDX[bone]]=1
        if 0:t=np.r_[t,t[:,::-1]+N];v=np.r_[v,v];u=np.r_[u,u];n=np.r_[n,-n];c=np.r_[c,c];a=np.r_[a,a*.8];W=np.r_[W,W];N*=2
        s.p.append(dict(v=v,t=t,u=np.asarray(u,float),n=n,c=c,a=a,mat=mat,slot=slot,W=W,rough=rough,keep=keep))
def grow(q,n):pass
def aniso(x,k):  # extra width goes round the body, none down it
    def f(e,L,n):
        d=x[e[:,0]]-x[e[:,1]];v=np.abs(d[:,1])/np.maximum(np.linalg.norm(d,axis=1),1e-9);return L*(k+(.992-k)*v**2)
    return f
def upper(body,J,G,o):
    """jacket or robe top: enlarged copy of torso and arms, draped"""
    w=W21[:13380];b=body[:13380];n=normals(b,tris(BF));tor=w[:,[0,1,2,3,5,6]].sum(1);armw=w[:,7:11].sum(1);ny=J[3][1]
    hem=o['hem'];neck=J[3][1]+.028
    ok=(tor+armw>.5)&((b[:,1]>hem-.02)|(armw>.45))&(w[:,4]<.02)&(w[:,3]<.62)&(w[:,11]+w[:,12]<.30)
    q=facesel(ok);q,u=compact(q);v=b[u];wv=w[u]
    v,q,(wv,nn,src)=subdiv(v,q,(wv,n[u],v));nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;t=tris(q)
    if o.get('fine'):v,q,(wv,nn)=subdiv(v,q,(wv,nn));nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;t=tris(q)
    v=smooth(v,t,3)
    x=v.copy();S=np.zeros(len(v));side=np.where(v[:,0]>0,1,-1);A=wv[:,7:11].sum(1)
    e=np.full(len(v),o.get('ease',.022))
    for k,s in((0,'L'),(1,'R')):
        a,f,h=J[IDX['arm'+s]],J[IDX['for'+s]],J[IDX['han'+s]];on=(wv[:,7+k]+wv[:,9+k])>.5
        la=np.linalg.norm(f-a);lf=np.linalg.norm(h-f);d1=(f-a)/la;d2=(h-f)/lf
        s1=np.clip((v-a)@d1,0,la);c1=a+s1[:,None]*d1;s2=np.clip((v-f)@d2,0,lf);c2=f+s2[:,None]*d2;far=np.linalg.norm(v-c1,axis=1)>np.linalg.norm(v-c2,axis=1)
        c=np.where(far[:,None],c2,c1);sp=np.where(far,la+s2,s1)/(la+lf);d=np.where(far[:,None],d2,d1);S=np.where(on,sp,S)
        # ulnar side: where the sleeve bag hangs
        dn=np.array([0,-1,-.55]);p=dn-d*(d@dn)[:,None];p/=np.linalg.norm(p,axis=1,keepdims=True)+1e-9
        rho=v-c;rl=np.linalg.norm(rho,axis=1)+1e-9;cs=np.clip(np.einsum('ij,ij->i',rho,p)/rl,-1,1);W_=np.interp(sp,o['sx'],o['sw']);E=np.interp(sp,o['sx'],o.get('se',[.02]*len(o['sx'])))
        grow_=np.maximum(cs,0)**.8
        bl=np.clip((wv[:,7+k]+wv[:,9+k]-.35)/.3,0,1)[:,None]
        x=np.where(on[:,None],x+(nn*E[:,None]+p*(grow_*W_)[:,None])*bl+nn*(1-bl)*e[:,None],x)
    off=~((wv[:,7:11].sum(1))>.5);x[off]+=(nn*e[:,None])[off]
    # open flare towards the hem
    if o.get('flare'):
        k=np.clip((hem+.30-v[:,1])/.30,0,1)*off;r=v[:,[0,2]]-J[1][[0,2]];x[:,[0,2]]+=r*(k*o['flare'])[:,None]
    x=smooth(x,t,2)
    top=(wv[:,3]>.30)|((v[:,1]>neck)&off);top=top|(o.get('pin',0)*(off&(v[:,1]<hem+.012))>0);fix=np.where(top)[0]
    if o.get('nosim'):y=x
    else:y=drape(x,t,fix,o['col'],steps=o.get('steps',200),restlen=aniso(x,o.get('scale',1.035)),thick=o.get('thick',.007),bend=o.get('bend',.12),g=2.6,it=22)
    y=smooth(y,t,1,.35)
    ang=np.where(off,np.arctan2(v[:,0],v[:,2])*.17,np.arctan2(nn[:,0],nn[:,2]*.7+nn[:,1]*.7)*.07);uv=np.c_[ang,np.where(off,v[:,1],S*.6)]
    # weights
    ww=wv.copy();ww[:,2]+=ww[:,3];ww[:,3]=0;ww[:,9]+=ww[:,11];ww[:,10]+=ww[:,12];ww[:,11:13]=0
    ww[:,0]+=ww[:,13]+ww[:,14];ww[:,13:]=0;return y,t,uv,ww,S*(~off),off
def ringr(b,w,J,y,N,off,mx=.35):
    """horizontal outline (max radius per direction) of the torso/hips at height y"""
    m=(w[:,[0,1,2,3,5,6,13,14]].sum(1)>.6)&(abs(b[:,1]-y)<.022);p=b[m];c=np.array([0,p[:,2].mean()]);a=np.arctan2(p[:,0],p[:,2]-c[1]);r=np.hypot(p[:,0],p[:,2]-c[1]);th=np.arange(N)/N*2*PI;R=np.array([max(r[np.abs((a-q+PI)%(2*PI)-PI)<.2],default=.1) for q in th]);R=(np.roll(R,1)+R*2+np.roll(R,-1))/4;return c,np.minimum(R+off,mx),th
def skirt(b,J,o):
    """tube of cloth hung from a ring: robes, chima. o: top,hem(length),circ [(t,circumference)],N,M"""
    w=W21[:13380];N,M=o['N'],o['M'];c,R0,th=ringr(b[:13380],w,J,o['top'],N,o.get('off',.016));L=o['len'];rg=np.random.default_rng(o.get('seed',3));V=[];rest=[]
    ph=rg.uniform(0,6.28,8);kk=rg.integers(5,o.get('kmax',15),8)
    per=np.hypot(R0*np.cos(th)-np.roll(R0*np.cos(th),1),R0*np.sin(th)-np.roll(R0*np.sin(th),1)).sum();tl=np.linspace(0,1,M+1)
    circ=np.interp(tl,*zip(*o['circ']));circ=np.maximum(circ,per*1.0);fl=o.get('flat',0)
    for j in range(M+1):
        t=tl[j];rr=circ[j]/2/PI*o.get('open',.86);k=min(1,t*3.2);r=R0*(1-k)+(rr*(1-.22*np.abs(np.cos(th))*(1-fl)))*k;f=sum(np.sin(kk[i]*th+ph[i]) for i in range(8))/8*o.get('fold',.05)*min(1,t*2.5);r=r+f
        if fl: # seated: cloth is thrown outwards and falls over the legs
            out=np.interp(t,[0,.12,1],[0,.02,L*.93]);dn=np.interp(t,[0,.12,1],[0,.10,.17]);r=R0+out+f*.8;y=o['top']-dn+.10*min(1,t*4)
        else:y=o['top']-t*L
        V.append(np.c_[r*np.sin(th),np.full(N,y),c[1]+r*np.cos(th)*(1 if fl else .92)])
    x=np.concatenate(V);idx=lambda j,i:j*N+i%N;Qs=np.array([(idx(j,i),idx(j+1,i),idx(j+1,i+1),idx(j,i+1)) for j in range(M) for i in range(N)]);t=tris(Qs)
    row=np.repeat(np.arange(M+1),N);col=np.tile(np.arange(N),M+1);ds=L/M
    def rl(e,Lr,n):
        a,b_=e[:,0],e[:,1];dr=np.abs(row[a]-row[b_]);dc=np.abs(col[a]-col[b_]);dc=np.minimum(dc,N-dc);cc=(circ[row[a]]+circ[row[b_]])/2/N;return np.hypot(dr*ds,dc*cc)
    y=drape(x,t,np.arange(N),o['col'],steps=o.get('steps',260),restlen=rl,thick=o.get('thick',.012),floor=o.get('floor',-1),bend=o.get('bend',.10),damp=.975,it=16)
    y=smooth(y,t,1,.3);uv=np.c_[col*(circ[row]/N),row*ds]
    # weights: pelvis near the ring, then shared by the legs
    W=np.zeros((len(y),21));yy=y[:,1];hip=J[13][1];kn=J[15][1];B=o.get('bone',2)
    s=np.clip((hip+.10-yy)/(hip+.10-kn*.9),0,1);s=s*s*(3-2*s);lr=np.clip(.5+y[:,0]/.20,0,1);lr=lr*lr*(3-2*lr);low=np.clip((kn-yy)/(kn*.8),0,1)*.45
    up=np.clip((yy-hip-.06)/.22,0,1);k=.80 if not o.get('stiff') else .55
    if o.get('sit'):s=s*0
    W[:,13]=s*lr*k*(1-low);W[:,15]=s*lr*k*low;W[:,14]=s*(1-lr)*k*(1-low);W[:,16]=s*(1-lr)*k*low;r=1-W.sum(1);W[:,0]=r*(1-up);W[:,2]=r*up*.6 if B==2 else 0;W[:,1]=r*up*(.4 if B==2 else 1);return y,t,uv,W
def pants(body,J,o):
    w=W21[:13380];b=body[:13380];n=normals(b,tris(BF));L=w[:,13:17].sum(1);q=facesel((L+w[:,0]+w[:,1]>.6)&(b[:,1]<o['top'])&(w[:,17]+w[:,18]<.35));q,u=compact(q);v,q,(wv,nn)=subdiv(b[u],q,(w[u],n[u]));t=tris(q);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    sh=wv[:,15:17].sum(1);S=np.zeros(len(v))
    for k,(a,c) in enumerate((('shiL','fooL'),('shiR','fooR'))):
        A_,B_=J[IDX[a]],J[IDX[c]];d=B_-A_;l=np.linalg.norm(d);z=np.clip((v-A_)@d/l/l,0,1);on=wv[:,15+k]>.45;S=np.where(on,1+z,S)
    e=np.interp(S,[0,1,1.45,1.8,2],o['ease']);x=v+nn*e[:,None];x=smooth(x,t,4,.5)
    fix=np.where((v[:,1]>o['top']-.05)|(S>1.93))[0];y=drape(x,t,fix,o['col'],steps=o.get('steps',160),scale=o.get('scale',1.06),thick=.007,bend=.1,floor=o.get('floor',-1));y=smooth(y,t,1,.3)
    ang=np.arctan2(nn[:,0],nn[:,2]);uv=np.c_[ang*.09,v[:,1] if not o.get('sit') else S*.45];ww=wv.copy();ww[:,1]+=ww[:,2:13].sum(1);ww[:,2:13]=0;ww[:,15]+=ww[:,17]+ww[:,19];ww[:,16]+=ww[:,18]+ww[:,20];ww[:,17:]=0;return y,t,uv,ww,S
def feet(M_,body,J,shoe,sock=(.93,.91,.85),bare=0,fem=0):
    w=W21[:13380];b=body[:13380];n=normals(b,tris(BF));f=w[:,17:21].sum(1);q=facesel((f>.4)|((w[:,15:17].sum(1)>.4)&(b[:,1]<J[17][1]+.10)&(b[:,1]>-1)&(f>.0)));q,u=compact(q);v=b[u];t=tris(q);ww=w[u].copy();ww[:,17]+=ww[:,19];ww[:,18]+=ww[:,20];ww[:,19:]=0
    if not bare:
        x=smooth(v,t,14,.5)+n[u]*.007;x[:,1]=np.maximum(x[:,1],.012);x=smooth(x,t,2);M_.add(x,t,x[:,[0,2]],sock,'cloth',0,ww,aoc=ao(x,t)*.9)
    if shoe:
        for s,k in((1,17),(-1,18)):
            m=(ww[:,k]>.5);p=v[m];ax=J[k+2]-J[k];ax[1]=0;ax/=np.linalg.norm(ax);sx=np.array([ax[2],0,-ax[0]]);c=p.mean(0);a_=(p-c)@ax;l0,l1=a_.min()-.012,a_.max()+.012;V=[];N_=20
            half=lambda z:.043*(1 if not fem else .88)*np.interp(z,[0,.08,.3,.62,.85,1],[.35,.72,.80,1.05,.80,.18])
            zz=np.linspace(0,1,N_);out=[(z,half(z)) for z in zz]+[(z,-half(z)) for z in zz[::-1]];K=len(out)
            prof=[(0,1.0,-.002),(1.0,1.03,.018),(1.0,1.0,.030),(.0,.80,.044)]
            for i,(z,h) in enumerate(out):pass
            rows=[]
            for (kk,sc,y) in prof:
                rows.append([c+ax*(l0+(l1-l0)*(.5+(z-.5)*(1.0 if kk or y<0 else .97)))+sx*h*sc+np.array([0,-c[1]+y+(.012 if z>.9 and y>.01 else 0)+(.012 if z<.12 and y>.02 else 0),0]) for z,h in out])
            V=np.array(rows).reshape(-1,3);bot=V[:K].mean(0);V=np.r_[V,[bot]];R_=len(prof);tt=[]
            for j in range(R_-1):
                for i in range(K):a=j*K+i;b_=j*K+(i+1)%K;tt+=[(a,b_,a+K),(b_,b_+K,a+K)]
            tt=np.array(tt);nn=normals(V,tt)
            if ((V[:-1]-c)*nn[:-1]).sum()<0:tt=tt[:,::-1]
            M_.add(V,tt,np.c_[V[:,0],V[:,2]]*1.0,shoe[0],shoe[1],0,bone=BONES[k],two=1)
class Surf: # look up the outer surface of finished garments
    def __init__(s,parts):s.v=np.concatenate([p[0] for p in parts]);s.n=np.concatenate([normals(p[0],p[1]) for p in parts]);s.W=np.concatenate([p[2] for p in parts])
    def front(s,x,y,sg=1,k=8):
        m=np.where(s.n[:,2]*sg>.12)[0];d=np.hypot(s.v[m,0]-x,s.v[m,1]-y);i=np.argsort(d)[:k];z=(s.v[m[i],2]*sg);w=1/(d[i]+.004)**2*np.exp((z-z.max())*60);w/=w.sum();j=m[i];n=(s.n[j]*w[:,None]).sum(0);return np.array([x,y,(s.v[j,2]*w).sum()]),n/np.linalg.norm(n),(s.W[j]*w[:,None]).sum(0)
def strip(M_,S,path,wid,col,mat='cloth',slot=0,lift=.004,sg=1,n=14,taper=1,free=0,dark=1.0,side=0):
    """ribbon laid on the surface along a path of (x,y)"""
    P=np.array(path,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];t=np.linspace(0,d[-1],n);px=np.interp(t,d,P[:,0]);py=np.interp(t,d,P[:,1]);
    for _ in range(3):px[1:-1]=(px[:-2]+px[1:-1]*2+px[2:])/4;py[1:-1]=(py[:-2]+py[1:-1]*2+py[2:])/4
    tx=np.gradient(px);ty=np.gradient(py);l=np.hypot(tx,ty);nx,ny=-ty/l,tx/l;C_=5;V=[];U=[];W=[];Nn=[]
    for i in range(n):
        w=wid*(1-(1-taper)*i/(n-1))
        for c in range(C_):
            f=c/(C_-1)-.5;p,nn,ww=S.front(px[i]+nx[i]*(f+side)*w,py[i]+ny[i]*(f+side)*w,sg);e=lift*(1-(2*abs(f))**4*.55);V.append(np.array([p[0],p[1],p[2]*sg])+nn*e);U.append((f*w,t[i]));W.append(ww)
    V=np.array(V);V[:,2]=V[:,2];T_=[]
    for i in range(n-1):
        for c in range(C_-1):a=i*C_+c;T_+=[(a,a+1,a+C_),(a+1,a+C_+1,a+C_)]
    T_=np.array(T_);nn=normals(V,T_)
    if (nn[:,2]*sg).sum()<0:T_=T_[:,::-1]
    M_.add(V,T_,np.array(U),col,mat,slot,np.array(W),keep=1,aoc=np.full(len(V),dark))
    return V.reshape(n,C_,3)
def tube(pts,r,k=6,cap=1):
    pts=np.array(pts,float);n=len(pts);r=np.broadcast_to(r,(n,));T_=np.gradient(pts,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;u=np.cross(T_[0],[.3,.1,1]);u/=np.linalg.norm(u);V=[];F_=[]
    for i in range(n):
        u=u-T_[i]*(u@T_[i]);u/=np.linalg.norm(u);w=np.cross(T_[i],u)
        for j in range(k):a=j/k*2*PI;V.append(pts[i]+(u*math.cos(a)+w*math.sin(a))*r[i])
    for i in range(n-1):
        for j in range(k):a=i*k+j;b=i*k+(j+1)%k;F_+=[(a,b,a+k),(b,b+k,a+k)]
    V=np.array(V);F_=np.array(F_);U=np.c_[np.tile(np.arange(k)/k,n),np.repeat(np.linspace(0,1,n),k)]
    nn=normals(V,F_)
    if ((V-np.repeat(pts,k,0))*nn).sum()<0:F_=F_[:,::-1]
    return V,F_,U
