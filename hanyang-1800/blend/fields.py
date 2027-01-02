# Values that belong to the points of a surface (stored light, movement of people), packed with the help of that surface. Used by pack.py; js/fields.js unpacks them.
# Light: the numbers of one point in all its directions and hours hang together, so a turn of the axes (one matrix a part) leaves only a few that matter. Movement: steps of MOVE metres.
# Each point is told from one it touches: corner a or b of the triangle that brings it in, the point before it, or a+b-c, c being the far corner across that edge. The differences go through an adaptive range coder.
# The places these values had in the file are left empty (zeros) for LZMA; the page fills them again, in the layout export.py gave them.
import json,numpy as np
from numba import njit
STEP,TOL=1.6,.7 # light: size of a step after the turn, and how far a value may stay from the truth so that nothing need be sent (in steps). Before the turn 1 = a step of export.STEPS
MOVE=.0002 # metres
BYSIZE=None # only in the lighter copy: how far light may stay from the truth follows the size of the surface and its brightness, see loose()
PLACE=CLOTH=0 # only in the lighter copy: the points of people themselves (metres) and their places on the cloth (parts of the picture) in steps of this size. 0: they stay as they are, for LZMA
OWN=60 # these use chances of their own, behind those of light and movement (which need 42 at most)
QZ=np.array([0,1,2,3,3,4,4,4]+[5]*5+[6]*11+[7],np.int64)
KM=96
@njit(cache=True)
def corners(t,nv):
    A=np.full((nv,3),-1,np.int32);hd=np.full(nv,-1,np.int32);nt=len(t)//3;nx=np.empty(3*nt,np.int32);seen=0
    for k in range(nt):
        for j in range(3):
            i=t[3*k+j]
            if i!=seen:continue
            a=b=-1
            for q in range(3):
                w=t[3*k+q]
                if q!=j and w<seen:
                    if a<0:a=w
                    elif w>a:b=a;a=w
                    else:b=w
            A[i,0]=a;A[i,1]=b
            if b>=0:
                e=hd[a]
                while e>=0:
                    m=e//3*3;x=t[m];y=t[m+1];z=t[m+2]
                    if x==b or y==b or z==b:
                        c=x+y+z-a-b
                        if c<i and c!=a and c!=b:A[i,2]=c;break
                    e=nx[e]
            seen+=1
        for j in range(3):v=t[3*k+j];nx[3*k+j]=hd[v];hd[v]=3*k+j
    return A
# ---- range coder; a chance is the mean of a quick and a slow running count
@njit(cache=True)
def fresh():return np.full((34100,2),32768,np.int64),np.array([0,0xFFFFFFFF,0,1,0],np.int64) # chances; low, range, held byte, bytes held, bytes written
@njit(cache=True)
def shift(o,s):
    if s[0]<(0xFF000000) or s[0]>=(0x100000000):
        c=s[0]>>(32);h=s[2]
        while s[3]>(0):o[int(s[4])]=np.uint8((h+c)&(255));s[4]+=(1);s[3]-=(1);h=(255)
        s[2]=(s[0]>>(24))&(255)
    s[3]+=(1);s[0]=(s[0]&(0x00FFFFFF))<<(8)
@njit(cache=True)
def bit(P,k,b,o,s):
    q=(P[k,0]+P[k,1])>>5;q=min(4088,max(8,q));x=(s[1]>>(12))*(q)
    if b:s[0]+=x;s[1]-=x;P[k,0]-=P[k,0]>>4;P[k,1]-=P[k,1]>>7
    else:s[1]=x;P[k,0]+=(65535-P[k,0])>>4;P[k,1]+=(65535-P[k,1])>>7
    while s[1]<(1<<24):s[1]=s[1]<<(8);shift(o,s)
@njit(cache=True)
def raw_(b,o,s):
    s[1]=s[1]>>(1)
    if b:s[0]+=s[1]
    while s[1]<(1<<24):s[1]=s[1]<<(8);shift(o,s)
# places of the chances: 0 which neighbour (4x3), 16 nothing new (4x9), 64 signs (KM), 256 zero or not (KM x 3 x 64), then sizes (KM x 8 x 20)
ZR=256;MG=ZR+KM*192
@njit(cache=True)
def encode(x,A,T,P,o,s,QZ,D0=0):
    nv,K=x.shape;out=np.zeros((nv,K),np.int32);st=np.zeros((nv+1,2),np.int64);q=np.zeros(K,np.int64);p=np.zeros(K,np.int64);bq=q.copy();bp=p.copy() # st: place nv stands for "none"
    for i in range(nv):
        a,b,c=A[i];best=2;bn=1<<60
        for k in range(4):
            if (k==0 and a<0) or (k==1 and b<0) or (k==2 and i>0 and (a==i-1 or b==i-1)) or (k==3 and c<0):continue
            z=k
            for d in range(K):
                p[d]=out[a,d] if k==0 else out[b,d] if k==1 else (out[i-1,d] if i else 0) if k==2 else out[a,d]+out[b,d]-out[c,d];v=x[i,d]
                w=p[d] if abs(v-p[d])<=T[i] else int(np.ceil(v-T[i])) if v>p[d] else int(np.floor(v+T[i]));q[d]=w;r=abs(w-p[d])
                if r:z+=3+(r if r<12 else 9+r//4)
            if z<bn:bn=z;best=k;bq[:]=q;bp[:]=p
        h=i-1 if i else nv;pc=st[h,0]*3;ps=st[h,1];s_=st[a if a>=0 else nv,1]
        bit(P,pc,best!=0,o,s)
        if best:
            bit(P,pc+1,best!=3,o,s)
            if best!=3:bit(P,pc+2,best==2,o,s)
        az=True
        for d in range(K):
            if bq[d]!=bp[d]:az=False;break
        bit(P,16+best*9+QZ[min(24,ps*4//K)]//3*3+QZ[min(24,s_*4//K)]//3,az,o,s);sm=0;last=0;k1=QZ[min(24,(ps+s_)*4//K)]
        for d in range(K):
            r=bq[d]-bp[d];m=abs(r);out[i,d]=bq[d]
            if not az:
                k2=QZ[min(24,sm*4//max(d,4))];bit(P,ZR+(d+D0)*192+(0 if last==0 else 1 if last<3 else 2)*64+k1*8+k2,m!=0,o,s)
                if m:
                    bit(P,64+d+D0,r<0,o,s);g=MG+((d+D0)*8+(k2 if d else k1))*20;j=0
                    while j<20:
                        bit(P,g+j,m-1!=j,o,s)
                        if m-1==j:break
                        j+=1
                    if j==20: # the rest as its length and its digits
                        w=m-20;n=0
                        while w>>(n+1):n+=1
                        for _ in range(n):raw_(1,o,s)
                        raw_(0,o,s)
                        for y in range(n-1,-1,-1):raw_(w>>y&1,o,s)
            sm+=m;last=m
        st[i,0]=best;st[i,1]=min(sm,65535)
    return out
# ---- the same backwards, only to check; js/fields.js is the one that counts
@njit(cache=True)
def get(P,k,b,s):
    q=(P[k,0]+P[k,1])>>5;q=min(4088,max(8,q));x=(s[1]>>12)*q
    if s[0]<x:s[1]=x;P[k,0]+=(65535-P[k,0])>>4;P[k,1]+=(65535-P[k,1])>>7;v=0
    else:s[0]-=x;s[1]-=x;P[k,0]-=P[k,0]>>4;P[k,1]-=P[k,1]>>7;v=1
    while s[1]<1<<24:s[1]<<=8;s[0]=s[0]<<8|b[s[2]];s[2]+=1
    return v
@njit(cache=True)
def getr(b,s):
    s[1]>>=1;v=0
    if s[0]>=s[1]:s[0]-=s[1];v=1
    while s[1]<1<<24:s[1]<<=8;s[0]=s[0]<<8|b[s[2]];s[2]+=1
    return v
@njit(cache=True)
def decode(nv,K,A,P,b,s,QZ,D0=0):
    out=np.zeros((nv,K),np.int32);st=np.zeros((nv+1,2),np.int64)
    for i in range(nv):
        a,b_,c=A[i];h=i-1 if i else nv;pc=st[h,0]*3;ps=st[h,1];s_=st[a if a>=0 else nv,1];best=0
        if get(P,pc,b,s):best=3 if not get(P,pc+1,b,s) else 1+get(P,pc+2,b,s)
        az=get(P,16+best*9+QZ[min(24,ps*4//K)]//3*3+QZ[min(24,s_*4//K)]//3,b,s);sm=0;last=0;k1=QZ[min(24,(ps+s_)*4//K)]
        for d in range(K):
            v=out[a,d] if best==0 else out[b_,d] if best==1 else (out[i-1,d] if i else 0) if best==2 else out[a,d]+out[b_,d]-out[c,d];m=0
            if not az:
                k2=QZ[min(24,sm*4//max(d,4))]
                if get(P,ZR+(d+D0)*192+(0 if last==0 else 1 if last<3 else 2)*64+k1*8+k2,b,s):
                    g=get(P,64+d+D0,b,s);w=MG+((d+D0)*8+(k2 if d else k1))*20;j=0
                    while j<20 and get(P,w+j,b,s):j+=1
                    m=j+1
                    if j==20:
                        n=0
                        while getr(b,s):n+=1
                        w=1
                        for _ in range(n):w=w*2+getr(b,s)
                        m=20+w
                    v+=-m if g else m
            out[i,d]=v;sm+=m;last=m
        st[i,0]=best;st[i,1]=min(sm,65535)
    return out
# ---- what to pack
def planar(raw,o,n,k,ty='u1'):a=np.frombuffer(raw,ty,n*k,o).reshape(k,n);return np.cumsum(a,1,dtype=np.dtype(ty)).T
def flat(v,ty):return np.diff(v.astype(ty),prepend=np.zeros(1,ty)).tobytes() # wraps in its own type, like export.delta
def faces(raw,o,m):b=np.frombuffer(raw,'u1',3*m,o).reshape(3,m).astype(np.int64);z=b[0]|b[1]<<8|b[2]<<16;return np.cumsum((z>>1)^-(z&1)).astype(np.int32)
def lit(H):
    """surfaces with stored light: numbers of the surface, then for every place where light lies its first byte"""
    if 'light' in H: # an area: one place for every direction the part may face
        D={}
        for k,e in H['light'].items():
            if 'v' in e:D.setdefault(k.split('@')[0],[]).append(e['v'])
        for k,V in D.items():yield H['parts'][k]['geo'],V
    elif 'lq' in H: # houses
        for q in [q for v in H.get('far',{}).values() for q in v]+list(H['parts'].values()):
            for z in'hy':
                if z in q:yield q[z],[q[z]['l']]
def people(H):return [g for g in H.values() if isinstance(g,dict) and 'W' in g and 'b' in g]
def loose(raw,g,x,ch,tint):
    """how far the light of each point may stay from the truth, in steps of STEP. Patches show on floors, walls and ceilings, most of all in dim rooms; but most points lie on brackets, tiles and laths no wider than a hand.
    BYSIZE: value for surfaces from 40 cm on, largest value, share of it that is left in the dark"""
    lo,hi,dark=BYSIZE;n=g['nv'];p=planar(raw,g['p'],n,3,'<u2')/65535*np.array(g['sz']);t=faces(raw,g['i'],g['ni']).reshape(-1,3);X=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);a=np.linalg.norm(X,axis=1);e=np.maximum(np.sqrt(a),np.where(X[:,1]>.9*a,.8,.15)*np.linalg.norm(p[t]-p[np.roll(t,1,1)],axis=2).max(1));big=np.zeros(n) # what is long and thin counts by its length too, above all the joints in a floor: they must not be lighter than the floor
    for k in range(3):np.maximum.at(big,t[:,k],e)
    l=[i for i,(c,_) in enumerate(ch) if c!=tint];b=np.sqrt((x[:,l]**2).mean(1));return np.maximum(np.clip(lo*.4/np.maximum(big,.001),lo,hi)*np.clip((b+2)/10,dark,1)/STEP,.5)
WT=dict(sky=1.25,tint=1.) # what counts more; all else 1
def split(raw):
    """-> the file without these values, what the page needs to know to fill them in, their packed bytes, and the file as the page will have it. None if there is nothing to do"""
    hl=int(np.frombuffer(raw[:4],'<u4')[0]);H=json.loads(raw[4:4+hl]);L=list(lit(H));F=people(H) if not L else []
    if not L and not F:return None
    SENT=[];body=bytearray(raw[4+hl:]);J=[];AUX=[];na=0;X=[];C={}
    if L:
        lq=[np.array(q,float) for q in H['lq']];nc=len(lq);tint=7 if nc==8 else 2;const=(0,6,7) if nc==8 else range(16);was=H.get('lv')
        for g,V in L:
            n=g['nv'];A=[planar(body,o,n,nc) for o in V];cols=[];ch=[]
            for c in range(nc):
                for a,o in zip(A,V):
                    v=np.interp(a[:,c].astype(float),lq[c],np.arange(len(lq[c]))) if was else a[:,c].astype(float)
                    if c in const and o!=V[0] and cols and ch[-1][0]==c and np.array_equal(cols[-1],v):ch[-1][1].append(o+c*n)
                    else:cols.append(v);ch.append([c,[o+c*n]])
            X.append((g,np.stack(cols,1),ch,corners(faces(body,g['i'],g['ni']),n)))
        def turn(Y,A):
            R=np.clip(Y-Y[np.maximum(A[:,0],0)],-12,12);return R.T@R
        wt=lambda ch:np.array([WT['sky'] if c==0 else WT['tint'] if c==tint else 1. for c,_ in ch])
        for g,x,ch,A in X: # small parts share their axes
            k=tuple(c for c,_ in ch);e=C.setdefault(k,[0]);e[0]=e[0]+turn(x*wt(ch),A)
        def axes(M,n):w,V=np.linalg.eigh(M);o=np.argsort(-w);return V[:,o]
        def aux(a):
            nonlocal na;a=np.asarray(a,'<i2').ravel();AUX.append(a);na+=a.size;return na-a.size
        sh={}
        def store(V,w):M=(V/w[:,None]*STEP).T;f=float('%.9g'%(np.abs(M).max()/32767));return f,np.round(M/f).astype(np.int16) # K x D
        P,s=fresh();o=np.zeros(sum(x.size for _,x,_,_ in X)*2+1000,np.uint8);bodies=[]
        for g,x,ch,A in X:
            k=tuple(c for c,_ in ch);w=wt(ch);D=len(ch);mean=np.round(x.mean(0)*64)
            if x.size>32000:V=axes(turn(x*w,A),D);f,M=store(V,w);at=aux(M)
            else:
                if k not in sh:V=axes(C[k][0],D);f,M=store(V,w);sh[k]=(V,f,M,aux(M))
                V,f,M,at=sh[k]
            Z=(x-mean/64)*w@V/STEP;keep=np.nonzero((Z.std(0)>.25)|(np.abs(Z).max(0)>3))[0];K=int(keep.max())+1 if len(keep) else 1;q=encode(Z[:,:K].copy(order='C'),A,loose(body,g,x,ch,tint) if BYSIZE else np.full(len(x),TOL),P,o,s,QZ);SENT.append(q)
            J.append(dict(n=g['nv'],i=g['i'],m=g['ni'],k=K,c=ch,u=aux(mean),a=at,f=f))
        H['lv']=1
    else:
        P,s=fresh();o=np.zeros(sum(g['nv']*(3*g['K']+5)*3 for g in F)+1000,np.uint8)
        for g in F:
            n=g['nv'];W=np.abs(np.array(g['W']).reshape(-1,g['K']));w=np.sqrt((W**2).mean(0)*.5+W.max(0)**2*.5);w=np.maximum(w,1e-6);top=[32767 if a else 127 for _,a in g['b']];x=np.concatenate([planar(body,b,n,3,'<i2' if a else 'i1')/top[k]*w[k]/MOVE for k,(b,a) in enumerate(g['b'])],1);A=corners(faces(body,g['i'],g['ni']),n);q=encode(x.copy(order='C'),A,np.full(n,.5),P,o,s,QZ);SENT.append(q);J.append(dict(n=n,i=g['i'],m=g['ni'],k=3*g['K'],b=g['b'],f=[float('%.9g'%(MOVE/w[k]*top[k])) for k in range(g['K'])]))
            for z,d0,st in(('p',OWN,PLACE),('u',OWN+3,CLOTH)): # whole numbers of steps, so that points in one place stay in one place
                if st:sz=g['sz'] if z=='p' else g['us'];k=len(sz);f=[float('%.9g'%max(1,st/(a/65535))) for a in sz];q=encode(np.ascontiguousarray(planar(body,g[z],n,k,'<u2')/f),A,np.full(n,.5),P,o,s,QZ,d0);SENT.append(q);J.append(dict(n=n,i=g['i'],m=g['ni'],k=k,e=g[z],f=f,d=d0))
    for _ in range(5):shift(o,s)
    side=o[1:int(s[4])].tobytes();h=json.dumps(H,separators=(',',':')).encode();h+=b' '*((-len(h))%4)
    for j in J: # what the page fills in itself
        for b,l in ([(b,j['n']) for _,O in j['c'] for b in O] if 'c' in j else [(j['e'],j['n']*2*j['k'])] if 'e' in j else [(b,j['n']*(6 if a else 3)) for b,a in j['b']]):body[b:b+l]=bytes(l)
    t=json.dumps(dict(j=J,t=H.get('lq',[])),separators=(',',':')).encode();t+=b' '*((-len(t))%4);empty=np.uint32(len(h)).tobytes()+h+bytes(body);tail=np.uint32(len(t)).tobytes()+t+(np.concatenate(AUX).tobytes() if AUX else b'')
    return empty,tail,side,fill(empty,tail,side,SENT)
def fill(empty,tail,side,sent=None):
    """the file as the page has it once these values are back in their places; sent: what must come out of the range coder"""
    P,_=fresh();s=np.array([int.from_bytes(side[:4],'big'),0xFFFFFFFF,4],np.int64);z=np.frombuffer(side+bytes(8),np.uint8);raw=bytearray(empty);at=4+int(np.frombuffer(empty[:4],'<u4')[0]);tl=int(np.frombuffer(tail[:4],'<u4')[0]);T=json.loads(tail[4:4+tl]);X=np.frombuffer(tail,'<i2',offset=4+tl)
    for y_,j in enumerate(T['j']):
        n,K=j['n'],j['k'];q=decode(n,K,corners(faces(empty,at+j['i'],j['m']),n),P,z,s,QZ,j.get('d',0));assert sent is None or np.array_equal(q,sent[y_])
        if 'c' in j:
            D=len(j['c']);M=X[j['a']:j['a']+K*D].reshape(K,D)
            for d,(c,O) in enumerate(j['c']):
                y=np.full(n,X[j['u']+d]/64)
                for k in range(K):y+=q[:,k]*(float(M[k,d])*j['f'])
                t=np.array(T['t'][c],float);y=np.clip(y,0,len(t)-1);e=np.minimum(y.astype(int),len(t)-2);r=flat(np.floor(t[e]+(t[e+1]-t[e])*(y-e)+.5),np.uint8)
                for o in O:raw[at+o:at+o+n]=r
        elif 'e' in j:
            for k,f in enumerate(j['f']):r=flat(np.clip(np.floor(q[:,k]*f+.5),0,65535),np.uint16);o=j['e']+2*n*k;raw[at+o:at+o+2*n]=r
        else:
            for k,((o,a),f) in enumerate(zip(j['b'],j['f'])):
                top=32767 if a else 127;v=np.clip(np.floor(q[:,3*k:3*k+3]*f+.5),-top,top);r=b''.join(flat(v[:,c],np.int16 if a else np.int8) for c in range(3));raw[at+o:at+o+len(r)]=r
    return bytes(raw)
