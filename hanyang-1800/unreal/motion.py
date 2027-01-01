"""Movement of people and animals for Unreal: python3 unreal/motion.py [people] [beasts] [critters] then `sheet` -> P_*.pkl, A_*.pkl (figure at rest) and *.mov.npz (32 moments) in $HANYANG_WORK/b, Source/tex/v00.png and v01.png
Every figure is a loop of 32 moments. The sheet v00 holds, for every point, how far it lies from its place at rest at each moment (east, south, up; 0.5 = not moved).
A block is 128 points wide; the 32 moments lie side by side, so moment f of a point is 1/32 f further to the right. The material moves the points.
v01 holds the direction each point faces, laid out in the same way."""
import os,sys,pickle,math,ctypes,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path[:0]=[HERE,ROOT+'/blend',ROOT+'/tools'];W=os.environ.get('HANYANG_WORK',ROOT+'/work');B=W+'/b/';TX=HERE+'/Hanyang/Source/tex/'
sys.path.append(W+'/pyx') # meshoptimizer, when it is installed there
F=32;BW=128;SH=4096;HM=8192;PI=math.pi
def weld(p):_,i,k=np.unique(np.round(p*2e4).astype(np.int64),axis=0,return_index=True,return_inverse=True);return i,k.ravel()
def simplify(o,t,p,a,w,n,err): # meshopt_simplifyWithAttributes with its argument types written out
    from meshoptimizer._loader import lib
    U,Z,P=ctypes.c_uint,ctypes.c_size_t,ctypes.POINTER;f=lib.meshopt_simplifyWithAttributes;f.restype=Z;f.argtypes=[P(U),P(U),Z,P(ctypes.c_float),Z,Z,P(ctypes.c_float),Z,P(ctypes.c_float),Z,P(ctypes.c_ubyte),Z,ctypes.c_float,U,P(ctypes.c_float)];g=lambda x,k:x.ctypes.data_as(P(k));t=np.ascontiguousarray(t,np.uint32).ravel()
    return f(g(o,U),g(t,U),len(t),g(p,ctypes.c_float),len(p),12,g(a,ctypes.c_float),a.shape[1]*4,g(w,ctypes.c_float),len(w),None,n,err,0,None)
def fewer(p,n,u,c,t,Q,top): # fewer triangles that fit all moments: only points of the model are kept, so the movement stays exact
    if len(weld(p)[0])<=top:return t
    a=np.concatenate([Q[::max(1,len(Q)//5)][:6].transpose(1,0,2).reshape(len(p),-1)*1.0,n*.012,c[:,:3]*.010,u[:,:2]*.004],1).astype(np.float32);h=float((p.max(0)-p.min(0)).max());o=np.zeros(t.size,np.uint32);w=np.ones(a.shape[1],np.float32)/h
    lo,hi=.05,1.;P=np.ascontiguousarray(p,np.float32);a=np.ascontiguousarray(a)
    for _ in range(9):
        g=(lo+hi)/2;m=simplify(o,t,P,a,w,int(t.size*g)//3*3,.05);k=len(weld(p[np.unique(o[:m])])[0])
        if k<=top:lo=g;best=o[:m].copy()
        else:hi=g
    return best.reshape(-1,3).astype(np.int64)
def rnd(P,k=F): # any number of moments of a loop -> 32, smoothly
    n=len(P)
    if n==k:return P
    f=np.fft.rfft(P,axis=0)
    m=k//2+1;g=np.zeros((m,)+P.shape[1:],complex);j=min(m,len(f));g[:j]=f[:j];return np.fft.irfft(g*k/n,k,axis=0)
def order(p): # neighbours on the body are neighbours in the sheet
    q=((p-p.min(0))/(np.ptp(p,axis=0).max()+1e-9)*1023).astype(np.int64);k=np.zeros(len(p),np.int64)
    for b in range(10):
        for a in range(3):k|=((q[:,a]>>b)&1)<<(3*b+a)
    return np.argsort(k,kind='stable')
def keep(name,Q,u,c,t,top=20000,rest=None,lift=None): # Q: moments x points x 3. lift: small change of shape that is the same at every moment
    from life import normals,save
    if rest is None:m=Q.mean(0);rest=int(((Q-m)**2).sum((1,2)).argmin())
    p=Q[rest].copy();n=normals(p,t)
    if lift is not None:p=p+lift;n=normals(p,t)
    t0=t;t=fewer(p,n,u,c,t,Q,top);i=np.unique(t);r=np.zeros(len(p),np.int64);r[i]=np.arange(len(i));D=(Q-Q[rest])[:,i];p,n,u,c,t=p[i],n[i],u[i],c[i],r[t];a,k=weld(np.c_[p]);o=order(p[a]);inv=np.zeros(len(a),np.int64);inv[o]=np.arange(len(a));e=0 if lift is None else lift;V=np.stack([normals(q+e,t0)[i][a[o]] for q in Q])
    np.savez(B+name+'.mov.npz',i=inv[k],D=D[:,a[o]].astype(np.float32),V=V.astype(np.float16));save(name,p,n,u,c,t);print('   points',len(a),'reach %.3f m'%np.abs(D).max(),'rest',rest,flush=True)
def pose(name,f): # points of a figure at moment f (0..32, between moments too): what the material does
    d=np.load(B+name+'.mov.npz');a=f%F;i=int(a);return (d['D'][i]*(1-(a-i))+d['D'][(i+1)%F]*(a-i))[d['i']]
ALL=lambda:sorted(f[:-8] for f in os.listdir(B) if f.endswith('.mov.npz'))
def sheet():
    import cv2,json
    N=ALL();y=0;I={};S=[];T=[]
    for k in N:
        z=np.load(B+k+'.mov.npz');D=z['D'];R=float(np.abs(D).max()*1.001)+1e-4;m=D.shape[1];h=-(-m//BW)
        if y+h>HM:sys.exit(f'the sheet is full at {k}')
        for X,O,m0 in((D/R*.5+.5,S,65535),(z['V']*.5+.5,T,255)):a=np.full((F,h*BW,3),.5);a[:,:m]=X[:,:,[0,2,1]];O.append(np.round(a*m0).reshape(F,h,BW,3).transpose(1,0,2,3).reshape(h,SH,3))
        I[k]=[y,round(R,5),m];y+=h
    H=y+(-y)%4;pad=lambda O:np.pad(np.concatenate(O),((0,H-y),(0,0),(0,0)),mode='edge')[...,::-1];cv2.imwrite(TX+'v00.png',pad(S).astype(np.uint16),[cv2.IMWRITE_PNG_COMPRESSION,4]);cv2.imwrite(TX+'v01.png',pad(T).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,4]);json.dump(dict(rows=H,of=I),open(HERE+'/motion.json','w'),indent=0);print('sheet: %d rows, %.0f + %.0f MB'%(H,os.path.getsize(TX+'v00.png')/2**20,os.path.getsize(TX+'v01.png')/2**20))
def uv(name): # where each point finds its movement, and how far 1 reaches in metres
    import json;J=json.load(open(HERE+'/motion.json'));y,R,_=J['of'][name];i=np.load(B+name+'.mov.npz')['i'];return np.c_[(i%BW+.5)/SH,(y+i//BW+.5)/J['rows']],R
# ---- bodies of rounded capsules with a bone for each: (from, to, radii, flattening, bone)
def body(C,s,k,box,soft,smoothing=2):
    from skimage.measure import marching_cubes
    from cloth import smooth
    from life import normals
    g=[np.arange(a,b,s) for a,b in box];G=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32)
    def sd(P):
        D=[]
        for a,b,ra,rb,sx,_ in C:q=np.array([sx,1,1]);a=np.array(a,float)/q;d=np.array(b,float)/q-a;v=P/q;h=np.clip(((v-a)@d)/(d@d+1e-9),0,1);D.append(np.linalg.norm(v-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h))
        return np.array(D)
    D=sd(G);r=D[0]
    for i,d in enumerate(D[1:],1):
        q=min(k,2.2*min(C[i][2],C[i][3])+.004);h=np.clip(.5+.5*(r-d)/q,0,1);r=r*(1-h)+d*h-q*h*(1-h)
    v,t,_,_=marching_cubes(np.maximum(r,.002-G[...,1]),0,spacing=(s,)*3);v+=[a[0] for a in g];t=t[:,::-1] if (normals(v,t)*(v-v.mean(0))).sum()<0 else t;v=smooth(v,t,smoothing);e=np.exp(-np.maximum(sd(v),0)/soft).T;nb=max(c[5] for c in C)+1;w=np.zeros((len(v),nb))
    for i,c in enumerate(C):w[:,c[5]]+=e[:,i]
    return v,t.astype(np.int64),w/w.sum(1,keepdims=True)
def rx(a):c,s=np.cos(a),np.sin(a);o,z=np.ones_like(c),np.zeros_like(c);return np.stack([np.stack([o,z,z],-1),np.stack([z,c,-s],-1),np.stack([z,s,c],-1)],-2)
def ry(a):c,s=np.cos(a),np.sin(a);o,z=np.ones_like(c),np.zeros_like(c);return np.stack([np.stack([c,z,s],-1),np.stack([z,o,z],-1),np.stack([-s,z,c],-1)],-2)
def rz(a):c,s=np.cos(a),np.sin(a);o,z=np.ones_like(c),np.zeros_like(c);return np.stack([np.stack([c,-s,z],-1),np.stack([s,c,z],-1),np.stack([z,z,o],-1)],-2)
def two(hip,foot,a,b,bend): # two-part leg in the plane of the step (z forward, y up): place of the knee
    d=foot-hip;l=np.clip(np.linalg.norm(d,axis=-1),abs(a-b)+1e-4,(a+b)*.9995);e=d/np.linalg.norm(d,axis=-1)[:,None];x=(a*a-b*b+l*l)/(2*l);h=np.sqrt(np.maximum(a*a-x*x,0));n=np.stack([-e[:,1],e[:,0]],-1)*bend;return hip+e*x[:,None]+n*h[:,None]
u=np.arange(F)/F;TAU=2*PI
def step(ph,S,duty,lift): # foot of one leg over the loop: on the ground it goes back as fast as the animal goes forward
    q=(u+ph)%1;s=np.clip((q-duty)/max(1e-6,1-duty),0,1);e=s*s*(3-2*s);v=duty*S;z=np.where(q<duty,v/2-S*q,-v/2+v*e+(0*s));return z,lift*np.sin(PI*s)**1.3
class Rig:
    def __init__(s,v,w,J):s.v=v;s.w=w;s.J=np.array(J,float);s.R=np.tile(np.eye(3),(F,len(J),1,1));s.T=np.zeros((F,len(J),3))
    def turn(s,b,R,by=None,at=None): # bone b turns about its joint and rides on bone `by`
        j=s.J[b] if at is None else np.array(at,float);s.R[:,b]=R if by is None else s.R[:,by]@R;c=np.tile(j,(F,1)) if by is None else s.put(by,j);s.T[:,b]=c-np.einsum('fij,j->fi',s.R[:,b],j)
    def put(s,b,p):return np.einsum('fij,j->fi',s.R[:,b],p)+s.T[:,b]
    def leg(s,body,up,lo,foot,ph,S,duty,lift,bend): # foot: point of the sole at rest
        h=s.J[up];k=s.J[lo];f=np.array(foot,float);zy=lambda p:np.array([p[2],p[1]]);a=np.linalg.norm(zy(k)-zy(h));b=np.linalg.norm(zy(f)-zy(k));z,y=step(ph,S,duty,lift);H=s.put(body,h);H[:,2]+=.24*z;hz=H[:,[2,1]];ft=np.stack([f[2]+z,f[1]+y],-1);kn=two(hz,ft,a,b,bend);an=lambda d:np.arctan2(d[...,0],-d[...,1]) # angle from straight down, forward positive
        A=an(kn-hz)-an(zy(k)-zy(h));C=an(ft-kn)-an(zy(f)-zy(k));K=np.stack([H[:,0]+k[0]-h[0],kn[:,1],kn[:,0]],-1);s.R[:,up]=rx(-A);s.T[:,up]=H-np.einsum('fij,j->fi',s.R[:,up],h);s.R[:,lo]=rx(-C);s.T[:,lo]=K-np.einsum('fij,j->fi',s.R[:,lo],k);return np.abs(np.linalg.norm(ft-hz,axis=1)).max()/(a+b)
    def moments(s,v=None,w=None):v=s.v if v is None else v;w=s.w if w is None else w;return np.einsum('vb,fbvi->fvi',w,np.einsum('fbij,vj->fbvi',s.R,v,optimize=True)+s.T[:,:,None],optimize=True)
NEW=('bea','run','lea','spe','cle','gro','ple','bow','war','scr');TEM=('mon','moh','mop','mor','abb','mow','nov','nun','nup','nuw','nus') # the last ones fill what was left of the sheet
# ---- people: the loop each figure was simulated in
def people(only=None):
    import life
    for name in life.FOLK:
        if only and name not in only:continue
        d=pickle.load(open(f'{W}/h/{life.FOLK[name][0]}_fin.pkl','rb'));Q=rnd(d['mu']+np.tensordot(d['W'],d['B'],1));p,u_,c,t,lift=life.dress(name,d,Q);keep('P_'+name,Q,u_,c,t,9900 if name[:3] in TEM else 12000 if name[:3] in NEW else 20000 if name[-1]=='0' else 14000,lift=lift)
# ---- ox and pony with their loads: a walk in which each foot stays where it is set down
def beasts():
    import life
    G=dict(ox=(1.12,.64,.10,.016),pony=(1.08,.62,.10,.015)) # length of one full step, share of it on the ground, lift, bob
    for k,(v,n,u_,c,t,w,J,H) in life.coats().items():
        S,du,li,bob=G[k];r=Rig(v,w,J);f=1 if k=='ox' else .92;z0,z1=(.50,-.72) if k=='ox' else (.44,-.62);b=J[0]
        r.turn(0,rz(.020*np.sin(TAU*u))@rx(.012*np.sin(2*TAU*u+.6)));r.T[:,0]+=np.stack([.012*np.sin(TAU*u+.3),-.012+bob*np.sin(2*TAU*u),0*u],-1)
        e=.075*np.sin(2*TAU*u+.9)+.02*np.sin(TAU*u);r.turn(3,rx(e)@ry(.035*np.sin(TAU*u)),0);r.turn(4,rx(-.55*e)@ry(.05*np.sin(TAU*u+1)),3);r.turn(20,rz(.16*np.sin(TAU*u+.4)+.10*np.sin(2*TAU*u))@rx(.06+.07*np.sin(TAU*u+2)),0)
        for q,(up,lo),ft,ph,bd in((1,(13,15),(z1+.02),0.,-1),(1,(7,9),(z0+.04),.75,1),(-1,(14,16),(z1+.02),.5,-1),(-1,(8,10),(z0+.04),.25,1)): # left hind, left fore, right hind, right fore
            x=J[up][0];R=r.leg(0,up,lo,(x,0,ft),ph,S,du,li,bd)
            print(k,up,'leg stretched to %.3f'%R)
        Q=r.moments();keep('A_'+k,Q,u_,c,t,15000)
        if k=='pony':pony_ridden(r,v,w,u_,c,t,J)
        ld={'ox':'M_x_load','pony':'M_x_sacks'}[k];import touch;p,n,uu,cc,tt=touch.load(ld);o=np.zeros((len(p),len(J)));o[:,0]=1;keep('A_'+{'ox':'load','pony':'sacks'}[k],r.moments(p,o),uu,cc,tt,9000)
def turned(v,near,w): # weights of the nearest points of the animal
    from scipy.spatial import cKDTree;return w[cKDTree(near).query(v)[1]]
def seated(name,Y,z,T,sway): # someone who sits on what moves: the first moment of their own loop, Y: height of the seat's reference point, T(points)->moments
    import life
    if not os.path.exists(f'{W}/h/{life.RIDE[name][0]}_fin.pkl'):print('MISSING',name);return
    d=pickle.load(open(f'{W}/h/{life.RIDE[name][0]}_fin.pkl','rb'));q=(d['mu']+np.tensordot(d['W'][:1],d['B'],1))[0];q=q+[0,Y,z];h=np.clip(q[:,1]-(Y+.5),0,1.2);Q=T(q);Q=Q+np.stack([sway[0][:,None]*h,sway[1][:,None]*0*h,sway[2][:,None]*h],-1)
    p,u_,c,t,lift=life.dress(name,d,Q);keep('P_'+name,Q,u_,c,t,12000,lift=lift)
def pony_ridden(r,v,w,u_,c,t,J): # saddle and bridle, rider, and the same pony standing tied to a rail
    import touch
    p,n,uu,cc,tt=touch.load('V_tack');b=np.zeros((len(p),len(J)));b[:,0]=1;hd=(p[:,1]>1.03)&(p[:,2]>.70);b[hd]=turned(p[hd],v,w);re=(p[:,1]>1.10)&(p[:,2]>.24)&(p[:,2]<=1.23)&(np.abs(p[:,0])<.14)&(p[:,1]>1.36-(p[:,2]-.25)*.55)&(p[:,2]<.88);k=np.clip((p[re,2]-.3)/.6,0,1)[:,None];o=np.zeros((1,len(J)));o[0,0]=1;b[re]=o*(1-k)+turned(np.array([[0,1.4,.9]]),v,w)*k;keep('A_tack',r.moments(p,b),uu,cc,tt,7000)
    T=lambda q:r.moments(q,np.repeat(o,len(q),0));sw=(-.016*np.sin(TAU*u+.5),0*u,.010*np.sin(2*TAU*u+1.2))
    for name in('rid0','rid1'):seated(name,SADDLE-RIDER,-.03,T,sw)
    s=Rig(v,w,J);s.turn(0,rz(.018*np.sin(TAU*u)));s.T[:,0]+=np.stack([.012*np.sin(TAU*u),-.010+0*u,0*u],-1);e=.16*np.clip(np.sin(TAU*u+.6),0,1)**2+.03*np.sin(TAU*u*3);s.turn(3,rx(e)@ry(.10*np.sin(TAU*u+1)),0);s.turn(4,rx(-.4*e)@ry(.10*np.sin(TAU*u*2+1)),3);s.turn(20,rz(.45*np.clip(np.sin(TAU*u*3),-.3,1)*np.sin(TAU*u*6))@rx(.05+0*u),0)
    for (up,lo),ft,bd in(((13,15),-.60,-1),((7,9),.48,1),((14,16),-.60,-1),((8,10),.48,1)):s.leg(0,up,lo,(J[up][0],0,ft),0.,0.,1.,0.,bd)
    keep('A_ponys',s.moments(),u_,c,t,9500);p,n,uu,cc,tt=touch.load('V_tacks');b=np.zeros((len(p),len(J)));b[:,0]=1;hd=(p[:,1]>1.03)&(p[:,2]>.70);b[hd]=turned(p[hd],v,w);re=(p[:,2]>.24)&(p[:,2]<.88)&(np.abs(p[:,0])<.14)&(p[:,1]>1.36-(p[:,2]-.25)*.55);k=np.clip((p[re,2]-.3)/.6,0,1)[:,None];b[re]=o*(1-k)+turned(np.array([[0,1.4,.9]]),v,w)*k;keep('A_tacks',s.moments(p,b),uu,cc,tt,6500)
RIDER=.59 # height of the rider's seat above their soles
SADDLE=1.165 # top of the seat of the saddle
def carried(): # chairs and litters borne by men, with whoever sits in them
    import touch,rides
    y=.007*np.sin(2*TAU*u+.4);a=.005*np.sin(TAU*u);sw=(-.012*np.sin(TAU*u+.6),0*u,.006*np.sin(2*TAU*u+.8));T=lambda q:np.einsum('fij,vj->fvi',rz(a),q)+np.stack([0*y,y,0*y],-1)[:,None]
    for k in('choh','gama','pyeong'):
        p,n,uu,cc,tt=touch.load('V_'+k);Q=T(p)
        if k=='choh': # half a turn of the wheel in a loop; it has eight spokes
            q,_,u2,c2,t2=touch.load('V_wheel');R=rides.WR;g=np.einsum('fij,vj->fvi',rx(PI*u),q-[0,R,0])+[0,R,0];Q=np.concatenate([Q,g],1);tt=np.concatenate([tt,t2+len(p)]);uu=np.concatenate([uu,u2]);cc=np.concatenate([cc,c2])
        keep('A_'+k,Q,uu,cc,tt,9500,rest=0)
    for k,h,z in(('min0',rides.PH+.066,CHOH_Z),('cou0',rides.PH+.035+.025,-.02)):
        seated(k,h,z,T,sw)
CHOH_Z=-.03
# ---- dogs, pig, hen, rat
def fur(p,s=.35):return np.c_[p[:,2]+.6*np.abs(p[:,0]),p[:,1]+.75*np.abs(p[:,0])]/s
def bits(L): # eyes, noses, combs: ellipsoids (centre, half axes, colour, layer, bone)
    P=[];U=[];C=[];T=[];BN=[];o=0
    for q,s,col,l,b in L:
        a,e=np.meshgrid(np.linspace(0,TAU,13),np.linspace(0,PI,8),indexing='ij');N=np.stack([np.cos(a)*np.sin(e),np.cos(e),np.sin(a)*np.sin(e)],-1).reshape(-1,3);i=(np.arange(12)[:,None]*8+np.arange(7)).ravel();P.append(N*s+q);U.append(N[:,:2]);C.append(np.tile([*col,float(l)],(len(N),1)));T.append(np.r_[np.c_[i,i+1,i+8],np.c_[i+1,i+9,i+8]]+o);BN+=[b]*len(N);o+=len(N)
    return np.concatenate(P),np.concatenate(U),np.concatenate(C),np.concatenate(T),np.array(BN)
def whole(v,t,w,col,L,s=.35):
    p,u_,c,tt,b=bits(L);e=np.zeros((len(p),w.shape[1]));e[np.arange(len(p)),b]=1;return np.r_[v,p],np.r_[fur(v,s),u_],np.r_[np.c_[col,np.full(len(v),257.)],c],np.r_[t,tt+len(v)],np.r_[w,e]
def shade(v,back,belly,y0,y1):h=np.clip((v[:,1]-y0)/(y1-y0),0,1)[:,None];h=h*h*(3-2*h);return np.array(belly)*(1-h)+np.array(back)*h
def dog(): # village dog of middling size, short yellow coat, pricked ears, curled tail; bones 0 trunk 1 neck 2 head 3 tail 4-11 legs 12 13 ears 14 chest/loin
    J=np.zeros((15,3));J[0]=(0,.40,0);J[1]=(0,.46,.21);J[2]=(0,.60,.33);J[3]=(0,.48,-.25);J[14]=(0,.40,-.02)
    C=[((0,.405,.13),(0,.415,.02),.105,.098,.80,0),((0,.415,.0),(0,.43,-.20),.088,.088,.80,14),((0,.42,.17),(0,.44,.21),.092,.080,.80,0),((0,.455,.20),(0,.60,.32),.074,.055,.85,1),((0,.625,.335),(0,.615,.37),.062,.055,.98,2),((0,.605,.385),(0,.585,.475),.036,.023,.95,2),
       ((0,.49,-.26),(0,.56,-.325),.028,.030,1,3),((0,.56,-.325),(.02,.635,-.305),.030,.028,1,3),((.02,.635,-.305),(.036,.650,-.245),.027,.021,1,3),((.036,.650,-.245),(.044,.615,-.205),.020,.004,1,3)]
    for q,i in((1,12),(-1,13)):C.append(((q*.034,.665,.335),(q*.052,.745,.345),.024,.006,.9,i));J[i]=(q*.034,.665,.335)
    A=[]
    for q,up,lo in((1,4,5),(-1,6,7)):x=q*.062;C+=[((x*.8,.40,.165),(x,.235,.135),.052,.028,.8,up),((x,.235,.135),(x,.055,.155),.0225,.0175,1,lo),((x,.028,.158),(x,.020,.188),.020,.017,1.1,lo)];J[up]=(x,.38,.165);J[lo]=(x,.235,.135);A.append((q,up,lo,(x,0,.165),1))
    for q,up,lo in((1,8,9),(-1,10,11)):x=q*.060;C+=[((x*.8,.41,-.205),(x,.265,-.195),.072,.036,.72,up),((x,.265,-.195),(x,.155,-.285),.032,.0195,.9,lo),((x,.155,-.285),(x,.050,-.262),.0185,.0165,1,lo),((x,.028,-.255),(x,.020,-.225),.020,.017,1.1,lo)];J[up]=(x,.39,-.215);J[lo]=(x,.265,-.180);A.append((q,up,lo,(x,0,-.245),-1))
    v,t,w=body(C,.0085,.045,((-.17,.17),(-.01,.78),(-.40,.52)),.012,2)
    col=shade(v,(1.,.98,.95),(1.45,1.50,1.60),.27,.40);m=np.clip((v[:,2]-.42)/.05,0,1)[:,None];col=col*(1-.55*m);fe=np.clip((.12-v[:,1])/.1,0,1)[:,None];col=col*(1-.35*fe)
    L=[((q*.031,.640,.383),(.0085,.0085,.006),(.018,.012,.010),3,2) for q in(1,-1)]+[((0,.592,.496),(.013,.010,.009),(.02,.017,.016),3,2)];return (*whole(v,t,w,col,L),J,A)
def dogs():
    p,u_,c,t,w,J,A=dog();S=.78 # trot: opposite legs together
    r=Rig(p,w,J);r.turn(0,rx(.02*np.sin(2*TAU*u))@rz(.015*np.sin(TAU*u)));r.T[:,0]+=np.stack([0*u,-.018+.014*np.cos(2*TAU*u),0*u],-1);r.turn(14,rx(-.02*np.sin(2*TAU*u+1))@ry(.04*np.sin(TAU*u)),0);r.turn(1,rx(.05*np.sin(2*TAU*u+.8)-.03),0);r.turn(2,rx(-.05*np.sin(2*TAU*u+.8)+.06)@ry(.05*np.sin(TAU*u)),1);r.turn(3,ry(.22*np.sin(TAU*u))@rx(.05*np.sin(2*TAU*u)),14);[r.turn(i,rx(.10*np.sin(2*TAU*u+2)),2) for i in(12,13)]
    for q,up,lo,ft,b in A:R=r.leg(0 if b>0 else 14,up,lo,ft,(0. if (q>0)==(b>0) else .5),S,.52,.055,1 if b<0 else -1);print('dog',up,'leg stretched to %.3f'%R)
    keep('A_dog',r.moments(),u_,c,t,6000)
    r=Rig(p,w,J);br=.5+.5*np.sin(4*TAU*u);k=lambda a,b,e=.05:np.clip((u-a)/e,0,1)*np.clip((b-u)/e,0,1);sm=lambda x:x*x*(3-2*x) # stands about: sniffs the ground, looks up, wags
    dn=sm(k(.08,.46,.09));lk=sm(k(.55,.92,.06));sn=dn*np.sin(TAU*u*9)*.05;r.turn(0,rx(.05*dn));r.T[:,0]+=np.stack([0*u,-.012*dn,0*u],-1);r.turn(14,rx(-.03*dn+.004*br),0);r.turn(1,rx(1.15*dn-.10*lk+sn)@ry(.30*np.sin(TAU*u*1)*dn),0);r.turn(2,rx(.30*dn-.05*lk)@ry(.55*lk*np.sin(TAU*(u-.55)/.37)),1);r.turn(3,ry(.45*np.sin(TAU*u*7)*(1-.7*dn)),14);[r.turn(i,rx(-.35*dn*0+.2*np.abs(np.sin(TAU*u*3+i))**8),2) for i in(12,13)]
    for q,up,lo,ft,b in A:r.leg(0 if b>0 else 14,up,lo,ft,.0,0.,1.,0.,1 if b<0 else -1)
    keep('A_dogs',r.moments(),u_,c,t,6000)
def pig(): # small black pig with a long snout and a sagging belly, rooting in the dirt
    J=np.zeros((13,3));J[0]=(0,.34,0);J[1]=(0,.36,.27);J[2]=(0,.42,-.42);C=[((0,.345,.20),(0,.33,-.02),.165,.178,.86,0),((0,.33,-.04),(0,.355,-.26),.178,.150,.86,0),((0,.27,.06),(0,.27,-.14),.125,.125,.9,0),((0,.36,.28),(0,.33,.42),.125,.098,.88,1),((0,.315,.44),(0,.265,.555),.072,.046,.95,1),((0,.265,.555),(0,.255,.590),.047,.043,1.05,1),((0,.44,-.40),(.012,.40,-.455),.016,.012,1,2),((.012,.40,-.455),(.004,.33,-.465),.012,.007,1,2)];A=[]
    for q,i in((1,11),(-1,12)):C+=[((q*.070,.425,.375),(q*.105,.455,.445),.030,.010,1.3,i)];J[i]=(q*.07,.425,.375)
    for q,up,lo in((1,3,4),(-1,5,6)):x=q*.095;C+=[((x*.9,.30,.19),(x,.15,.18),.066,.036,.85,up),((x,.15,.18),(x,.035,.19),.031,.026,1,lo)];J[up]=(x,.29,.19);J[lo]=(x,.15,.18);A.append((up,lo,(x,0,.195),1))
    for q,up,lo in((1,7,8),(-1,9,10)):x=q*.095;C+=[((x*.9,.32,-.27),(x,.18,-.27),.085,.044,.8,up),((x,.18,-.27),(x,.10,-.315),.036,.028,1,lo),((x,.10,-.315),(x,.035,-.300),.027,.026,1,lo)];J[up]=(x,.30,-.27);J[lo]=(x,.18,-.265);A.append((up,lo,(x,0,-.300),-1))
    v,t,w=body(C,.0115,.05,((-.24,.24),(-.01,.60),(-.52,.68)),.016,2);col=np.tile([.105,.10,.105],(len(v),1))*(1+.25*np.sin(v[:,:1]*30+v[:,2:]*17)*np.sin(v[:,1:2]*22));s=np.clip((v[:,2]-.575)/.02,0,1)[:,None];col=col*(1-s)+np.array([.62,.46,.42])*s;m=np.clip((.20-v[:,1])/.15,0,1)[:,None]*.6;col=col*(1-m)+np.array([.34,.30,.25])*m
    p,u_,c,t,w=whole(v,t,w,col,[((q*.062,.385,.455),(.007,.008,.007),(.02,.014,.012),3,1) for q in(1,-1)]+[((q*.015,.258,.632),(.006,.009,.004),(.04,.02,.02),3,1) for q in(1,-1)])
    r=Rig(p,w,J);ro=np.sin(TAU*u*3);r.turn(0,rx(.055+.012*ro));r.T[:,0]+=np.stack([.010*np.sin(TAU*u),-.012+0*u,.012*np.sin(TAU*u*3+1)],-1);r.turn(1,rx(.52+.16*ro)@ry(.30*np.sin(TAU*u)+.08*np.sin(TAU*u*2)),0);r.turn(2,rz(.5*np.sin(TAU*u*6))@ry(.4*np.sin(TAU*u*5)),0);[r.turn(i,rx(.22*np.sin(TAU*u*3+i)+.25*np.abs(np.sin(TAU*u+i))**6),1) for i in(11,12)]
    for i,(up,lo,ft,b) in enumerate(A):
        g=np.clip((np.mod(u+i*.25,1)-.80)/.16,0,1);r.leg(0,up,lo,ft,0.,0.,1.,0.,b) if 0 else r.leg(0,up,lo,ft,i*.25,.05,.84,.03,-b)
    print('pig lowest point of the snout %.3f'%r.moments()[:,w[:,1]>.9,1].min());keep('A_pig',r.moments(),u_,c,t,4500)
def hen(): # pecks, looks about, scratches; bones 0 body 1 neck 2 head 3 tail 4-7 legs
    J=np.zeros((8,3));J[0]=(0,.20,0);J[1]=(0,.235,.07);J[2]=(0,.345,.115);J[3]=(0,.235,-.10);C=[((0,.195,.035),(0,.205,-.06),.080,.072,.86,0),((0,.185,.075),(0,.215,.08),.060,.055,.86,0),((0,.235,.075),(0,.335,.110),.044,.024,.92,1),((0,.350,.118),(0,.352,.130),.024,.021,.92,2),((0,.235,-.09),(0,.300,-.165),.046,.026,.42,3)]+[((q*.006,.262,-.12),(q*x,y,z),.024,.0045,.55,3) for q,x,y,z in((1,.012,.372,-.205),(-1,.014,.350,-.232),(1,.020,.318,-.250),(-1,.018,.284,-.252),(0,0,.385,-.170))];A=[]
    for q in(1,-1):C.append(((q*.062,.215,.03),(q*.055,.195,-.105),.034,.014,.45,0))
    v,t,w=body(C,.0075,.03,((-.12,.12),(.07,.42),(-.28,.18)),.010,2);w=np.c_[w,np.zeros((len(v),8-w.shape[1]))];f=1+.22*np.sin(v[:,2:]*95+3*np.sin(v[:,1:2]*70))*np.sin(v[:,1:2]*105);col=np.ones((len(v),3))*f*1.05;nk=np.clip((v[:,1]-.24)/.04,0,1)[:,None]*(v[:,2:]>.03);col=col*(1+nk*np.array([.35,.22,.02]));tl=np.clip((-v[:,2:]-.13)/.05,0,1);col=col*(1-.8*tl)
    L=[((q*.0205,.356,.128),(.004,.0045,.0045),(.02,.012,.01),3,2) for q in(1,-1)]+[((0,.378+.004*np.sin(i*2),.105+i*.0095),(.0035,.0125,.0075),(.42,.035,.025),3,2) for i in range(5)]+[((q*.008,.326,.138),(.004,.013,.006),(.42,.035,.025),3,2) for q in(1,-1)]+[((0,.347,.156),(.0055,.0055,.016),(.55,.36,.12),3,2)]
    for q,up,lo in((1,4,5),(-1,6,7)):
        x=q*.034;J[up]=(x,.165,.0);J[lo]=(x,.085,-.012);A.append((up,lo,(x,0,.0)));Y=(.52,.33,.09)
        L+=[((x,.140,-.003),(.017,.034,.022),(.55,.42,.30),3,up),((x,.105,-.009),(.0062,.024,.0062),Y,3,up),((x,.047,-.007),(.0052,.043,.0052),Y,3,lo)]+[((x+math.sin(a)*.020,.005,-.002+math.cos(a)*.020),(.0045+abs(math.sin(a))*.010,.0045,.0045+abs(math.cos(a))*.016),Y,3,lo) for a in(-.5,0,.5,PI)]
    p,u_,c,t,w=whole(v,t,w,col,L,.16);c[len(v):len(v)*0+len(c),3]=3
    r=Rig(p,w,J);k=lambda a,e=.055:np.clip(1-np.abs(np.mod(u-a+.5,1)-.5)/e,0,1);pk=np.maximum.reduce([k(a) for a in(.09,.19,.28,.53,.62)]);dn=np.clip(np.maximum(pk,.72*((u>.06)&(u<.31))+.72*((u>.50)&(u<.65))),0,1);lo_=(u>.68)|(u<.03);lk=np.where(lo_,np.round(np.sin(TAU*u*2.7)*1.5)/1.5,0)*.75
    r.turn(0,rx(.44*dn));r.T[:,0]+=np.stack([0*u,-.030*dn,.012*dn],-1);r.turn(1,rx(1.22*dn+.34*pk)@ry(.4*lk),0);r.turn(2,rx(.10*dn)@ry(.9*lk),1);r.turn(3,rx(-.12*dn)@ry(.05*np.sin(TAU*u*3)),0)
    for i,(up,lo,ft) in enumerate(A):r.leg(0,up,lo,ft,.62+i*.5,.045,.86,.022,-1)
    Q=r.moments();print('hen beak lowest %.3f'%Q[:,(w[:,2]>.9),1].min());keep('A_hen',Q,u_,c,t,2600)
def rat(): # the scanned rat, set running
    import touch
    from market import scan,proto
    from lib import Mesh,rotm
    m=Mesh(1);m.scatter(scan('street_rat'),[np.eye(3)],[(0,0,0)],0.);p,n,u_,c,t=m.arrays() if not m.expand() else m.expand()[:5];print('rat',p.min(0).round(3),p.max(0).round(3),len(t));p=p*1.45;p[:,1]-=p[:,1].min();z=p[:,2];L=np.ptp(z);zz=(z-z.min())/L;y=p[:,1]/max(p[:,1].max(),1e-6);Q=np.stack([p+np.stack([.010*np.sin(TAU*(f/F*2)-zz*5)*(1.3-zz),.010*np.abs(np.sin(TAU*f/F*2))*(y>.15)+0*z,.018*np.sin(TAU*(f/F*4)+np.sign(p[:,0])*1.2+(zz>.5)*PI)*np.clip(1-y*2.6,0,1)],-1) for f in range(F)]);keep('A_rat',Q,u_,c,t.astype(np.int64),1800)
def critters():dogs();pig();hen();rat()
if __name__=='__main__':
    J=sys.argv[1:]
    if J and J[0]=='people':people(J[1:])
    else:
        for j in J or['people','beasts','critters','sheet']:globals()[j]()
