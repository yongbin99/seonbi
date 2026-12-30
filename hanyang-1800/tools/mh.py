# MakeHuman (CC0) body data: load, morph, pose, smooth. Units metres, y up, +z front, feet on y=0.
import gzip,json,struct,math,os,functools,numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/raw/mh/'
TY={'Uint8Array':'u1','Uint16Array':'<u2','Uint32Array':'<u4','Float32Array':'<f4'}
@functools.lru_cache(None)
def pack(f):
    d=gzip.decompress(open(R+f,'rb').read());n=struct.unpack('<I',d[4:8])[0];j=json.loads(d[8:8+n]);o=(8+n+3)//4*4
    return j['meta'],{a['name']:np.frombuffer(d,TY[a['type']],a['length'],o+a['offset']) for a in j['arrays']}
M,A=pack('base.pack');BASE=A['positions'].reshape(-1,3).astype(float);FV=A['faceVerts'].reshape(-1,4).astype(int);FU=A['faceUVs'].reshape(-1,4).astype(int);UV=A['uvs'].reshape(-1,2).astype(float)
BN=M['bones'];BI={b['name']:i for i,b in enumerate(BN)};PAR=[BI.get(b['parent'],-1) for b in BN]
ORD=[];_s=set()
while len(ORD)<len(BN):
    for i,p in enumerate(PAR):
        if i not in _s and(p<0 or p in _s):ORD.append(i);_s.add(i)
W=np.zeros((len(BASE),len(BN)));_o=A['wOff'];_r=np.repeat(np.arange(len(BASE)),np.diff(_o));W[_r,A['wBone'][:len(_r)]]+=A['wVal'][:len(_r)];W/=np.maximum(W.sum(1,keepdims=True),1e-9)
TM,TA=pack('targets.pack')
@functools.lru_cache(None)
def target(n): # indices and offsets are stored as running differences
    o,l,s=TM['targets'][n][:3];ix=np.cumsum(TA['idx'][o:o+l].astype(np.int64));d=np.zeros((l,3))
    for k,c in enumerate('xyz'):d[:,k]=np.cumsum((TA[c+'lo'][o:o+l].astype(np.uint16)|(TA[c+'hi'][o:o+l].astype(np.uint16)<<8)).view(np.int16).astype(np.int64)).astype(np.int16)*s
    return ix,d
def shape(w):
    v=BASE.copy()
    for n,k in w.items():
        if n not in TM['targets']:print('no target',n);continue
        for s in((n,) if 'l-' not in n.split('/')[-1][:2] else (n,n.replace('/l-','/r-'))):
            ix,d=target(s);v[ix]+=d*k
    return v
def joint(v,b,e='head'):return v[M['joints'][b+'____'+e]].mean(0)
# ---- reduced skeleton
BONES=['hips','spine','chest','neck','head','claL','claR','armL','armR','forL','forR','hanL','hanR','thiL','thiR','shiL','shiR','fooL','fooR','toeL','toeR']
BP=[-1,0,1,2,3,2,2,5,6,7,8,9,10,0,0,13,14,15,16,17,18]
KEY={'hips':('root','spine05','pelvis'),'spine':('spine04','spine03'),'chest':('spine02','spine01','breast'),'neck':('neck',),'cla':('clavicle','shoulder01'),'arm':('upperarm',),'for':('lowerarm',),'han':('wrist','metacarpal','finger'),'thi':('upperleg',),'shi':('lowerleg',),'foo':('foot',),'toe':('toe',)}
def _map(n):
    for k,v in KEY.items():
        if n.startswith(v):return BONES.index(k+(n[-1] if len(k)==3 else ''))
    return 4
MAP=np.array([_map(b['name']) for b in BN]);W21=np.zeros((len(BASE),21))
for i,m in enumerate(MAP):W21[:,m]+=W[:,i]
HEAD=['root','spine04','spine02','neck01','head','clavicle.L','clavicle.R','upperarm01.L','upperarm01.R','lowerarm01.L','lowerarm01.R','wrist.L','wrist.R','upperleg01.L','upperleg01.R','lowerleg01.L','lowerleg01.R','foot.L','foot.R','toe3-1.L','toe3-1.R']
def rot(ax,a):
    ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax);x,y,z=ax;c,s=math.cos(a),math.sin(a);C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def align(a,b):
    a=a/np.linalg.norm(a);b=np.asarray(b,float);b=b/np.linalg.norm(b);c=np.cross(a,b);s=np.linalg.norm(c);d=a@b
    return np.eye(3) if s<1e-8 and d>0 else rot(c if s>1e-8 else [1,0,0],math.atan2(s,d))
def pose(v,aim={},local={},curl=(22,30,18),thumb=10,extra=None):
    """aim: reduced bone -> world direction of the segment; local: mh bone -> extra rotation. returns posed verts and 4x3 globals per MH bone"""
    J=np.array([joint(v,b['name']) for b in BN]);T=np.array([joint(v,b['name'],'tail') for b in BN]);n=len(BN);G=np.zeros((n,3,3));P=np.zeros((n,3))
    first={HEAD[i]:BONES[i] for i in range(21)};nxt={'armL':'lowerarm01.L','armR':'lowerarm01.R','forL':'wrist.L','forR':'wrist.R','thiL':'lowerleg01.L','thiR':'lowerleg01.R','shiL':'foot.L','shiR':'foot.R','hanL':'finger3-1.L','hanR':'finger3-1.R','fooL':'toe3-1.L','fooR':'toe3-1.R','claL':'upperarm01.L','claR':'upperarm01.R'}
    for i in ORD:
        p=PAR[i];g=np.eye(3) if p<0 else G[p];nm=BN[i]['name'];P[i]=J[i] if p<0 else P[p]+G[p]@(J[i]-J[p])
        r=first.get(nm)
        if r and r in aim:
            d=J[BI[nxt[r]]]-J[i];a=aim[r];tw=0
            if len(a)==4:tw=a[3];a=a[:3]
            g=align(g@d,a)@g
            if tw:g=rot(a,tw)@g
        if nm in local:g=local[nm]@g
        if nm.startswith('finger'):
            f=int(nm[6]);k=int(nm[8])-1;s=nm[-1];w=BI['wrist.'+s];fd=J[BI['finger3-1.'+s]]-J[w];sd=J[BI['finger5-1.'+s]]-J[BI['finger2-1.'+s]];nrm=np.cross(fd,sd);fdir=T[i]-J[i];ax=np.cross(fdir,nrm)*(1 if s=='L' else 1)
            pn=nrm if s=='R' else nrm
            # hinge so that the finger bends toward the palm
            ax=np.cross(fdir,np.array([0,0,0])+PALM(J,s))
            q=curl[s] if isinstance(curl,dict) else curl # one bend for both hands, or one for each
            g=g@rot(ax,math.radians(q[k] if f>1 else (q[3] if len(q)>3 else thumb)))
        G[i]=g
    if extra is not None:P=P+extra
    Rv=np.einsum('vb,bij->vij',W,G);t=np.einsum('vb,bi->vi',W,P-np.einsum('bij,bj->bi',G,J));return np.einsum('vij,vj->vi',Rv,v)+t,G,P
def PALM(J,s):
    w=J[BI['wrist.'+s]];a=J[BI['finger2-1.'+s]]-w;b=J[BI['finger5-1.'+s]]-w;n=np.cross(a,b);n/=np.linalg.norm(n);return n if s=='L' else -n
def red(G,P):  # joints of the reduced skeleton after posing
    return np.array([P[BI[h]] for h in HEAD])
def tris(q):
    t=[]
    for a,b,c,d in q:
        t.append((a,b,c))
        if d!=a and d!=c:t.append((a,c,d))
    return np.array(t)
def normals(v,t):
    n=np.zeros_like(v);f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    for k in range(3):np.add.at(n,t[:,k],f)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def proxy(f,v):
    m,a=pack(f);r=a['refs'].reshape(-1,3).astype(int);w=a['weights'].reshape(-1,3);o=a['offsets'].reshape(-1,3).astype(float)*np.array([abs(v[s[0]][i]-v[s[1]][i])/s[2] for i,s in enumerate(m['scale'])]);p=np.einsum('vk,vkj->vj',w,v[r])+o
    q=a['faceVerts'].reshape(-1,4).astype(int);u=a['faceUVs'].reshape(-1,4).astype(int);return p,q,u,a['uvs'].reshape(-1,2).astype(float),r,w
