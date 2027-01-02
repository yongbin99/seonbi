"""The ground of the whole city for Unreal: hills, lanes, yards, fields, all streams and the river. python3 unreal/land.py -> $HANYANG_WORK/b/C_*.pkl
Heights come from the page (unreal/city.sh). Layer 150 is the ground material: mud, loose earth, wetness, and a fourth number for what grows there: 0 bare, up to 1 undergrowth, up to 2 bare granite, down to -1 field. Loose earth from 1 up to 2 is sand or gravel.
The market quarter keeps its finer streets (U_jong*, U_nam, puddles, ditches, litter); the ground is let down under them."""
import base64,io,json,math,os,pickle,sys,numpy as np
from PIL import Image,ImageDraw
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,uniform_filter,binary_dilation,binary_erosion,distance_transform_edt
import ground as Gd
HERE=Gd.HERE;ROOT=Gd.ROOT;W=Gd.W;B=Gd.B;CY=W+'/cy/';WD=Gd.WD;sst=Gd.sst;noise=Gd.noise
X0,Z0,D,N=-3655.,-4651.,2.,4097;FX,FZ,FD,FN,FE=-9005.,-9001.,50.,361,501 # the far ground: 18 km from north to south, 25 km from west to east
NOW=json.load(open(CY+'now.json')) # streams and roads after every rebuilt area moved or added some; WD, the map as drawn first, is what the streets were filled by
_z=np.load(CY+'terr.npz');T,F=_z['T'],_z['F']
def bil(A,x,z,x0,z0,d):
    n,m=A.shape;i=np.clip((np.asarray(x,float)-x0)/d,0,m-1.001);j=np.clip((np.asarray(z,float)-z0)/d,0,n-1.001);a=i.astype(int);b=j.astype(int);u=i-a;v=j-b;return A[b,a]*(1-u)*(1-v)+A[b,a+1]*u*(1-v)+A[b+1,a]*(1-u)*v+A[b+1,a+1]*u*v
def height(x,z):
    x=np.asarray(x,float);z=np.asarray(z,float);inn=(x>=X0)&(x<=X0+D*(N-1))&(z>=Z0)&(z<=Z0+D*(N-1));y=bil(F,x,z,FX,FZ,FD)
    x,z=np.broadcast_arrays(x,z);y=np.array(y);S_=[(a,b,D*(n-1),D*(m-1),H) for a,b,n,m,H in HB]+[(X0,Z0,D*(N-1),D*(N-1),T)]
    for a,b,w,d,H in S_:
        k=(x>=a)&(x<=a+w)&(z>=b)&(z<=b+d)
        if np.any(k):y[k]=bil(H,x[k],z[k],a,b,D)
    return y
# the banks of the rivers and the land round Cheongnyangsa: pieces of finer ground that meet the far ground along its 50 m lines. Some overlap: all show the same heights there, and only the rim of all of them together runs out into the far ground
RV=1.9;HB=[]
def rim(a,b,n,m,P=30): # metres to the nearest place that belongs to none of the pieces
    j,i=np.mgrid[:m+2*P-1,:n+2*P-1];x=a+D*(i-P+.5);z=b+D*(j-P+.5);k=np.zeros(x.shape,bool)
    for a_,b_,n_,m_ in _z['at'].tolist():k|=(x>a_)&(x<a_+D*(n_-1))&(z>b_)&(z<b_+D*(m_-1))
    d=distance_transform_edt(np.pad(k,1,'edge'))[1:-1,1:-1];d=np.minimum(np.minimum(d[:-1,:-1],d[1:,:-1]),np.minimum(d[:-1,1:],d[1:,1:]))-1 # from the cells to their corners
    return np.maximum(d,0)[P-1:P-1+m,P-1:P-1+n]*D
for q,(a,b,n,m) in enumerate(_z['at'].tolist()):
    A,Q=np.meshgrid(a+D*np.arange(n),b+D*np.arange(m));w=sst(0,40,rim(a,b,n,m));HB.append((a,b,n,m,(_z[f'B{q}']*w+bil(F,A,Q,FX,FZ,FD)*(1-w)).astype(np.float32)))
_sh=None
def outer(x,z,d=8.,_c={}): # metres to the rim of all painted pieces together
    if not _c:
        q=_sh[0];a=min(b[1] for b in q)-80;b=min(b[2] for b in q)-80;i=np.arange(a,max(b_[1] for b_ in q)+1104,d);j=np.arange(b,max(b_[2] for b_ in q)+1104,d);X,Z=np.meshgrid(i,j);k=np.zeros(X.shape,bool)
        for _,u,v in q:k|=(X>u)&(X<u+1024)&(Z>v)&(Z<v+1024)
        _c.update(d=distance_transform_edt(k)*d,a=a,b=b)
    return bil(_c['d'],x,z,_c['a'],_c['b'],d)
def shore(x,z,y): # on the finer ground, where a later piece lies over an earlier one: roads, trodden earth, trees as painted on the page, how much of the bank is sand, and where this applies at all. Magenta (road and trees at once) marks the channel of a stream: nothing is painted there
    global _sh
    if _sh is None:q=json.load(open(CY+'shore.json'));_sh=q['bank'],np.asarray(Image.open(io.BytesIO(base64.b64decode(q['png']))).convert('RGB')).astype(np.float32)/255
    x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float));O=np.zeros((5,)+x.shape)
    for i,(_,a,b) in enumerate(_sh[0]):
        m=np.minimum(np.minimum(x-a,a+1024-x),np.minimum(z-b,b+1024-z))/1024;k=m>.003
        if not k.any():continue
        w=np.where(O[4][k]>0,sst(.01,.05,m[k]),1.);P=_sh[1][i*512:i*512+512];c=[bil(P[...,j],x[k],z[k],a+1,b+1,2.) for j in range(3)];no=np.clip(4*(np.minimum(c[0],c[2])-c[1])-2.4,0,1);c[0],c[2]=c[0]*(1-no),c[2]*(1-no);n=.35*noise(x[k],z[k],40.,3);O[:,k]=O[:,k]*(1-w)+np.stack([c[0],c[1],c[2],(1-sst(3.3,4.7,y[k]+n*1.4))*(1-.6*c[1]),np.ones_like(w)])*w
    k=O[4]>0
    if k.any():O[:,k]*=sst(10,51,outer(x[k],z[k]))
    return O
def damp(y,x,z):return 1-sst(RV+.1,RV+.75,y+.18*noise(x,z,9.,4)) # the edge of the river
# ---- streams: one search tree over all of them
SP,SG,SW,SD,SI,SF,SL,SR=[],[],[],[],[],[],{},[]
for i,s in enumerate(NOW['streams']):
    p=np.array(s['p']).reshape(-1,2);f=Gd.fine(p,.5);l=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];q=np.linspace(0,l[-1],len(f));SF.append(f);SP.append(f);SG.append(np.interp(q,l,s['g']));SW.append(np.interp(q,l,np.broadcast_to(s['w'],len(l)))/2);SD.append(np.interp(q,l,np.broadcast_to(s.get('dd',s['d']),len(l)).astype(float)));SI.append(np.full(len(f),i));SR.append(np.interp(q,l,np.array(s['rk'],float)) if 'rk' in s else np.zeros(len(f))) # rk: here the bed is bare rock
    if 'sl' in s:a=np.array(s['sl'],float).reshape(-1,2);SL[i]=cKDTree(f),f,np.gradient(f,axis=0),np.stack([np.interp(q,l,a[:,j]) for j in(0,1)],1) # banks left as the water made them: how far out their foot lies on each side
CP,CG,CW,CD,CI,CR=map(np.concatenate,(SP,SG,SW,SD,SI,SR));TR=cKDTree(CP);WM=CW.max()
def stream(x,z): # metres outside (positive) or inside a channel; height of the bank, half width, depth, which
    x=np.asarray(x,float);d,i=TR.query(np.c_[x.ravel(),np.asarray(z,float).ravel()],k=2,distance_upper_bound=60);i=np.minimum(i,len(CP)-1);e=np.where(np.isfinite(d),d-CW[i],99.);k=e.argmin(1);r=np.arange(len(k));q=i[r,k];s=x.shape;return e[r,k].reshape(s),CG[q].reshape(s),CW[q].reshape(s),CD[q].reshape(s),CI[q].reshape(s)
def rocky(x,z): # how much of the channel is bare rock here: the bed, its sides and the rim
    d,i=TR.query(np.c_[np.ravel(x),np.ravel(z)]);return ((1-sst(.5,2.2,d-CW[i]+.5*noise(np.ravel(x),np.ravel(z),2.3,8)))*CR[i]).reshape(np.shape(x))
def bed(x,z):
    e,g,w,d,i=stream(x,z);u=np.clip((e+w)/w,0,1);y0=g+np.interp(u,Gd.BED[:,0],Gd.BED[:,1])+.05*noise(x,z,3.,2)+.03*noise(x,z,1.1,4);y1=g-d-.02-.12*(1-u*u)+.04*noise(x,z,1.3,4);b=np.where(i==0,y0,y1);wl=np.where(i==0,g-3.0,g-d+.07);y=np.where(e<0,b,height(x,z)+.012-.02*(e<.4)-.05*sst(3.9,5.2,e))
    dry=sst(0,.16,b-wl);o=[y,np.where(e<0,1-.6*dry,.3),np.where(e<0,.5*dry,.6),np.where(e<0,1-.8*dry,.1)]
    for j in SL:
        k=np.where((i==j)&(e<.4))
        if not len(k[0]):continue
        t,f,T_,L_=SL[j];c=t.query(np.c_[x[k],z[k]])[1];s=(z[k]-f[c,1])*T_[c,0]-(x[k]-f[c,0])*T_[c,1];q=np.where(s<0,L_[c,0],L_[c,1]);g_,d_,u_=g[k],d[k],np.maximum(0,(e[k]+w[k])/w[k]);h=np.clip((u_-q)/np.maximum(1-q,.02),0,1);n=noise(x[k],z[k],1.7,6)
        a=np.where(u_<q,y[k],g_-d_-.14+(d_+.15)*h**.85+.10*n*h*(1-h)*4*.5);gr=q<.8;up=sst(.02,.40,a-(g_-d_+.07));o[0][k]=np.where(gr&(e[k]<0),a,o[0][k]);m=gr&(e[k]<.2);o[1][k]=np.where(m,.15*(1-up),o[1][k]);o[2][k]=np.where(m,1.45+.55*up*(1-sst(.75,1.,u_+.12*n)),o[2][k]);o[3][k]=np.where(m,1-up,o[3][k])
    r=rocky(x,z);o[1]=o[1]*(1-.9*r);o[2]=o[2]*(1-r)+.15*r;return tuple(o)
def masks():
    x=X0+D*np.arange(N);X,Z=np.meshgrid(x,Z0+D*np.arange(N));X=X.astype(np.float32);Z=Z.astype(np.float32)
    pad=lambda a:np.pad(a.astype(np.float32)/255,((0,1),(0,1)),'edge');s1,s2=[np.asarray(Image.open(io.BytesIO(base64.b64decode(open(CY+f'splat{k}.json').read()))).convert('RGB')) for k in(1,2)];road,built,forest=[pad(s1[...,i]) for i in range(3)];field,chan,rock=[pad(s2[...,i]) for i in range(3)]
    # smaller lanes, sharp to the metre
    im=Image.new('L',((N-1)*2,(N-1)*2),0);dr=ImageDraw.Draw(im)
    for r in NOW['roads']:p=np.array(r['p'],float).reshape(-1,2);q=(p-[X0,Z0])/D*2;dr.line([tuple(v) for v in q],fill=255,width=max(2,round(r['w'])),joint='curve')
    ln=gaussian_filter(np.asarray(im,np.float32)/255,1.1)[::2,::2];ln=np.pad(ln,((0,1),(0,1)),'edge');ln=np.maximum(ln,sst(.25,.7,road)).astype(np.float32)
    near=binary_dilation(chan>.05,iterations=6);im=Image.new('L',(N,N),0);dr=ImageDraw.Draw(im)
    for f,w in zip(SF,SW):dr.line([tuple(v) for v in (f[::4]-[X0,Z0])/D],fill=1,width=int(w.max()+12))
    near=near|(np.asarray(im)>0);e=np.full((N,N),99.,np.float32);dep=np.zeros((N,N),np.float32);j,i=np.where(near);a=stream(X[j,i],Z[j,i]);e[j,i]=a[0];dep[j,i]=a[3]
    urb=gaussian_filter((built>.4).astype(np.float32),14);wild=1-sst(.03,.12,urb)
    gd=np.load(CY+'gard.npy');g=np.pad(np.kron(gd,np.ones((2,2),np.uint8)),((0,1),(0,1)),'edge')
    return X,Z,ln,forest,built,field,rock,e,dep,urb,wild,g
def paved(): # courts laid with stone or fine earth: where the ground can hide below them
    C=json.load(open(CY+'sites.json'));import touch;im=Image.new('L',((N-1)*2,(N-1)*2),0);dr=ImageDraw.Draw(im);out=[]
    for a,L in C.items():
        for q in L:
            if not q[6]:continue
            nm,x,y,z,r=q[:5];p,n,u,c,t=touch.load(nm[0]);p=np.array(p,float);co,si=math.cos(r),math.sin(r);wx=x+p[:,0]*co+p[:,2]*si;wz=z-p[:,0]*si+p[:,2]*co;w=p.copy();w[:,0]=wx;w[:,2]=wz;w[:,1]=p[:,1]+height(wx,wz)-y*0;nn=np.array(n,float);n2=nn.copy();n2[:,0]=nn[:,0]*co+nn[:,2]*si;n2[:,2]=-nn[:,0]*si+nn[:,2]*co
            out.append((a,nm[0],(w,n2,u,c,t)));g=(np.c_[wx,wz]-[X0,Z0])/D*2;T_=g[t];up=np.abs(nn[t].mean(1)[:,1])>.7
            for k in T_[up]:dr.polygon([tuple(v) for v in k],fill=1)
    return out,np.asarray(im)>0
def save(k,m): # an unchanged model keeps its file, so that nothing after it is made again
    b=pickle.dumps(tuple(np.ascontiguousarray(a) for a in m));f=B+k+'.pkl'
    if not os.path.exists(f) or open(f,'rb').read()!=b:open(f,'wb').write(b)
def tiles():
    X,Z,ln,forest,built,field,rock,e,dep,urb,wild,g=masks();Y=T.copy()
    dj=np.full((N,N),99.,np.float32);dn=dj.copy();b=(X>-420)&(X<760)&(Z>-160)&(Z<360);dj[b]=Gd.near(Gd.JL,X[b],Z[b])[2];dn[b]=Gd.near(Gd.NL,X[b],Z[b])[2];jx=(X>Gd.JL[0,0]+3)&(X<Gd.JL[-1,0]-3)
    P,pm=paved();cov=pm[::2,::2];cov=np.pad(cov,((0,1),(0,1)),'edge');deep=binary_erosion(cov,iterations=2);edge=cov&~deep
    dx=np.gradient(T,D,axis=1);dz=np.gradient(T,D,axis=0);n0=noise(X,Z,8,5);n1=noise(X,Z,14,2)
    mud=np.clip(.25+.55*ln*(.7+.5*n0)+.2*n1,0,1);loose=np.clip(.75-.6*ln,0,1);wet=np.clip(.55*ln*np.maximum(0,noise(X,Z,11,9)),0,1)
    n2=noise(X,Z,27,3)+.5*noise(X,Z,6.3,7);bare=np.maximum(sst(.05,.5,ln),.75*sst(.25,.8,built))
    v=np.maximum(sst(.12,.45,forest),wild*sst(-.9,.5,n2));n3=noise(X,Z,4.6,11);v=np.maximum(v,wild*(.62+.3*sst(-1,1,n3)));v=np.maximum(v,np.clip(.52+.18*n2+.24*n3,0,.95)); # weeds and trodden grass wherever nobody walks daily
    v=np.where(g==2,0,np.where(g==1,np.maximum(v,.5+.4*sst(-.6,.6,n2)),v));v=v*(1-bare);v=np.where((e<4)&(e>0),np.maximum(v,.8*sst(-.4,.6,n2)*(1-bare)),v);v=np.where(g==4,np.clip(.62+.2*n2+.3*n3,.1,.95),v)
    rk=sst(.25,.7,rock+.16*n2)*(g!=2);v=np.where(rk>.02,np.maximum(v,0)+rk*(2-np.maximum(v,0)),v);fi=sst(.25,.5,field)*(1-sst(.08,.3,ln))*(g==0)*(forest<.2)*(built<.2);v=np.where((fi>.02)&(rk<.05),v*(1-fi)-fi,v)
    if CR.any(): # the rock on both sides of the gorge
        b=slice(*[int((q-Z0)/D) for q in(CP[CR>0,1].min()-12,CP[CR>0,1].max()+12)]),slice(*[int((q-X0)/D) for q in(CP[CR>0,0].min()-12,CP[CR>0,0].max()+12)]);r=rocky(X[b],Z[b]);v[b]=np.maximum(v[b],0)*(1-r)+2*r;loose[b]*=1-r;mud[b]*=1-.8*r
    sh=shore(X,Z,T)[3];v=v*(1-sh);mud=mud*(1-sh);loose=loose*(1-sh)+2*sh;wet=np.maximum(wet*(1-sh),sh*damp(T,X,Z))
    dip=np.where((dj<12.4)&jx,.7,0)+np.where((dn<10.4)&(Z>12)&(Z<297)&~((dj<12.4)&jx),.7,0);dip=np.where(deep,.35,np.where(edge,.03,0))+dip;dip=np.where(e<.9,dep+1.3,np.where(e<4.4,np.maximum(dip,.04),dip))
    busy=binary_dilation((ln>.1)|(built>.2)|(e<14)|cov|(g>0)|(sh>.02),iterations=6)
    K=32;nb=(N-1)//K;fine=np.zeros((nb,nb),bool)
    for j in range(nb):
        for i in range(nb):fine[j,i]=busy[j*K:j*K+K+1,i*K:i*K+K+1].any()
    print('fine blocks',int(fine.sum()),'of',nb*nb,flush=True);H=Y.copy() # heights on the seams between fine and coarse blocks run straight from one coarse point to the next
    for j in range(nb):
        for i in range(nb):
            if not fine[j,i]:continue
            a,c=j*K,i*K;t=np.linspace(0,1,5)
            def seam(row,idx):
                l=Y[idx];l2=np.interp(np.arange(K+1),np.arange(0,K+1,4),l[::4]);H[idx]=l2;dip[idx]=0
            if j>0 and not fine[j-1,i]:seam(0,(a,slice(c,c+K+1)))
            if j<nb-1 and not fine[j+1,i]:seam(0,(a+K,slice(c,c+K+1)))
            if i>0 and not fine[j,i-1]:seam(0,(slice(a,a+K+1),c))
            if i<nb-1 and not fine[j,i+1]:seam(0,(slice(a,a+K+1),c+K))
    H=H-dip;tot=0;hid=binary_erosion(deep|(dj<8)&jx,iterations=2)
    PN=[];cut=np.zeros((N,N),bool);e8=np.linspace(0,1,9);q8,p8=np.meshgrid(e8[:8]+1/16,e8[:8]+1/16,indexing='ij') # a pond: the ground is cut open under its coping, a quarter of a metre at a time
    def wetp(x,z,m):
        o=np.zeros(np.shape(x),bool)
        for px,pz,c,s,w,d,R,f in json.load(open(CY+'ponds.json')):dx,dz=x-px,z-pz;a=dx*c-dz*s;b=dx*s+dz*c;o|=(np.abs(a)<w+m)&(np.abs(b)<d+m)&(b<f+m)&(a*a+b*b<(R+m)**2)
        return o
    for px,pz,*_ in json.load(open(CY+'ponds.json')):
        i0=max(0,int((px-90-X0)/D));j0=max(0,int((pz-90-Z0)/D));J_,I_=np.meshgrid(np.arange(j0,j0+90),np.arange(i0,i0+90),indexing='ij')
        w=wetp(X0+D*(I_[...,None]+e8[None,None,::1].repeat(9).reshape(9,9).ravel()),Z0+D*(J_[...,None]+np.tile(e8,9)),.15).any(-1);cut[J_[w],I_[w]]=True
    print('cells cut open for ponds',int(cut.sum()),'in coarse blocks',int((cut[:-1,:-1]&~np.kron(fine,np.ones((K,K),bool))).sum()),flush=True)
    def openc(A,C): # the pieces of a cut cell that stay dry
        O=[]
        for a,c in zip(A,C):
            k=~wetp(X0+D*(c+p8),Z0+D*(a+q8),.15);j,i=np.where(k)
            if len(j):O.append((a+np.stack([j,j+1,j,j,j+1,j+1],1).reshape(-1)/8,c+np.stack([i,i,i+1,i+1,i,i+1],1).reshape(-1)/8)) # (row, column) of three corners each
        return [np.concatenate(v) for v in zip(*O)] if O else None
    def mix(M,a,c):b=np.minimum(a.astype(int),N-2);d=np.minimum(c.astype(int),N-2);u=a-b;w=c-d;return M[b,d]*(1-u)*(1-w)+M[b+1,d]*u*(1-w)+M[b,d+1]*(1-u)*w+M[b+1,d+1]*u*w
    for tj in range(0,nb,8):
        for ti in range(0,nb,8):
            idx=[]
            for j in range(tj,tj+8):
                for i in range(ti,ti+8):
                    s=1 if fine[j,i] else 4;a=np.arange(j*K,j*K+K,s);c=np.arange(i*K,i*K+K,s);A,C=np.meshgrid(a,c,indexing='ij');A=A.ravel();C=C.ravel()
                    if s==1:k=~cut[A,C]&~(hid[A,C]&hid[A+1,C]&hid[A,C+1]&hid[A+1,C+1]);A,C=A[k],C[k]
                    q=lambda a,c:a*N+c;idx.append(np.r_[np.c_[q(A,C),q(A+s,C),q(A,C+s)],np.c_[q(A,C+s),q(A+s,C),q(A+s,C+s)]])
            t=np.concatenate(idx);i,inv=np.unique(t,return_inverse=True);a,c=i//N,i%N;p=np.c_[X[a,c],H[a,c],Z[a,c]].astype(float);n=np.c_[-dx[a,c],np.ones(len(a)),-dz[a,c]];n/=np.linalg.norm(n,axis=1,keepdims=True)
            m=[p,n,p[:,[0,2]]/2,np.c_[mud[a,c],loose[a,c],wet[a,c],np.full(len(a),350.)],inv.reshape(-1,3),v[a,c].astype(np.float32)]
            qa,qc=np.where(cut[tj*K:(tj+8)*K,ti*K:(ti+8)*K]);w=openc(qa+tj*K,qc+ti*K) if len(qa) else None
            if w:
                a,c=w;M=lambda G:mix(G,a,c);g=np.stack([-M(dx),np.ones(len(a)),-M(dz)],1);g/=np.linalg.norm(g,axis=1,keepdims=True);r=np.stack([X0+D*c,M(H),Z0+D*a],1);z=np.arange(len(a)).reshape(-1,3)+len(p)
                m=[np.concatenate(q) for q in zip(m,(r,g,r[:,[0,2]]/2,np.stack([M(mud),M(loose),M(wet),np.full(len(a),350.)],1),z,M(v).astype(np.float32)))]
            save(f'C_g{ti//8:02d}{tj//8:02d}',tuple(m));tot+=len(m[4])
    print('ground',tot,'triangles',flush=True)
    # courts, joined into one model for each area
    by={}
    for a,k,m in P:by.setdefault(a,[]).append(m)
    for a,l in by.items():
        o=0;O=[[],[],[],[],[]]
        for m in l:
            for q,w in zip(O,(*m[:4],np.asarray(m[4])+o)):q.append(w)
            o+=len(m[0])
        save('C_p_'+a,tuple(map(np.concatenate,O)))
    np.savez_compressed(CY+'masks.npz',v=np.round(v*50).astype(np.int8),ln=(ln*255).astype(np.uint8),e=np.clip(e*8,-120,120).astype(np.int8),cov=cov)
def unploughed(X,Z): # 0 within 6 m of the plots round Uireung, so that no field runs over the lawns of the tomb; 1 from 10 m on
    from scipy.ndimage import distance_transform_edt as edt;x0,z0=X[0,0],Z[0,0];o=np.ones(X.shape)
    for P in json.load(open(CY+'now.json'))['plots']:
        P=np.array(P,float)
        if P.ndim!=2 or len(P)<3 or (P.min(0)<[x0,z0]).any() or (P.max(0)>[X[0,-1],Z[-1,0]]).any():continue
        im=Image.new('L',X.shape[::-1],0);ImageDraw.Draw(im).polygon([tuple(q) for q in ((P-[x0,z0])/D).tolist()],fill=1);o*=sst(6,10,edt(np.array(im)==0)*D)
    return o
def shores(): # the ground of the harbours where it lies outside the finer ground of the city
    OS=np.asarray(Image.open(ROOT+'/jongno/data/outer_s.png').convert('RGB')).astype(np.float32)/255;n=0
    for q,(a,b,nx,nz,H) in enumerate(HB):
        X,Z=np.meshgrid(a+D*np.arange(nx),b+D*np.arange(nz));H=H.astype(float);road,built,tree,sand,_=shore(X,Z,H);so=[bil(OS[...,i],X,Z,WD['ox']+16,WD['oz']+16,32.) for i in range(3)];bk=np.clip(sand*1.6,0,1)
        forest=np.maximum(so[0]*.9,tree)*(1-np.maximum(bk,built));n0=noise(X,Z,8,5);n1=noise(X,Z,14,2);n2=noise(X,Z,27,3)+.5*noise(X,Z,6.3,7);n3=noise(X,Z,4.6,11);e=stream(X,Z)[0]
        mud=np.clip(.25+.55*road*(.7+.5*n0)+.2*n1,0,1);loose=np.clip(.75-.6*road,0,1);wet=np.clip(.55*road*np.maximum(0,noise(X,Z,11,9)),0,1);bare=np.maximum(sst(.05,.5,road),.85*sst(.25,.8,built))
        v=np.maximum(sst(.12,.45,forest),np.clip(.62+.3*sst(-1,1,n3)+.12*n2,0,.95))*(1-bare);fi=sst(.0,.5,noise(X,Z,120,8)+.3)*(1-np.clip(1.5*(road+built+bk+forest),0,1))*(H<34);fi=fi*unploughed(X,Z) if q==28 else fi;v=v*(1-fi)-fi;dx=np.gradient(H,D,axis=1);dz=np.gradient(H,D,axis=0);rk=sst(.34,.6,np.hypot(dx,dz)+.06*n2)*(1-bk)*(1-bare);v=np.maximum(v,0)+rk*(2-np.maximum(v,0))+np.minimum(v,0)*(1-rk)
        v=v*(1-sand);mud*=1-sand;loose=loose*(1-sand)+2*sand;wet=np.maximum(wet*(1-sand),sand*damp(H,X,Z));Y=H-np.where(e<.9,stream(X,Z)[3]+1.3,0);N_=np.stack([-dx,np.ones_like(H),-dz],-1);N_/=np.linalg.norm(N_,axis=-1,keepdims=True)
        inn=(X>=X0)&(X<=X0+D*(N-1))&(Z>=Z0)&(Z<=Z0+D*(N-1));dry=H>RV-1.2;J_,I_=np.meshgrid(np.arange(nz-1),np.arange(nx-1),indexing='ij');c4=lambda M:np.stack([M[:-1,:-1],M[1:,:-1],M[:-1,1:],M[1:,1:]]);keep=~c4(inn).all(0)&c4(dry).any(0)
        for a_,b_,n_,m_,_ in HB[:q]:cx,cz=a+D*(I_+.5),b+D*(J_+.5);keep&=~((cx>a_)&(cx<a_+D*(n_-1))&(cz>b_)&(cz<b_+D*(m_-1))) # the first piece draws it
        for j in range(4):
            for i in range(4):
                k=keep&(J_*4//(nz-1)==j)&(I_*4//(nx-1)==i)
                if not k.any():continue
                o=(J_[k]*nx+I_[k]);t=np.r_[np.c_[o,o+nx,o+1],np.c_[o+1,o+nx,o+nx+1]];i_,inv=np.unique(t,return_inverse=True);f_=lambda M:M.ravel()[i_]
                p=np.c_[f_(X),f_(Y),f_(Z)];save(f'C_gb{q}{j}{i}',(p,N_.reshape(-1,3)[i_],p[:,[0,2]]/2,np.c_[f_(mud),f_(loose),f_(wet),np.full(len(i_),350.)],inv.reshape(-1,3),f_(v).astype(np.float32)));n+=len(t)
    print('river banks',n,'triangles')
def banks(x,z): # grass comes down to the water, where it is not rock
    v=grass_(x,z);r=rocky(x,z);return (np.maximum(v,0)*(1-r)+2*r+np.minimum(v,0)*(1-r)).astype(np.float32)
def grass_(x,z):
    e,g,w,d,i=stream(x,z);M=np.load(CY+'masks.npz') if not _v else None
    if M is not None:_v.append(M['v']/50.)
    v=np.where(e>.4,bil(_v[0],x,z,X0,Z0,D),0);n=noise(x,z,2.6,5);return np.where(e>.4,np.where(e<3,np.maximum(v,np.clip(.5+.3*n,0,.9)*(v!=0)),v),np.where(i==0,0,np.clip(.45+.35*n,0,.9)*sst(-1.3,-.2,e)*np.where(np.isin(i,list(SL)),.45,1))).astype(np.float32)
_v=[]
def gorge(line,h): # bare rock over the bed and both sides of a channel, with the stone of the boulders (surface 5) and coordinates that follow the slope: the ground itself is painted from above and would smear on a steep side
    d=np.gradient(line,axis=0);d/=np.hypot(*d.T)[:,None];L=np.arange(-h-3.2,h+3.21,.35);X=line[:,:1]-d[:,1:]*L;Z=line[:,1:]+d[:,:1]*L;r=rocky(X,Z);Y=bed(X,Z)[0]+(.30*sst(.3,.7,r)-.08)*(b_:=sst(-1.3,-.3,stream(X,Z)[0]))-.13*(1-b_)+.10*r*noise(X,Z,1.6,31)+.16*r*noise(X,Z,4.5,32)*b_
    P=np.stack([X,Y,Z],-1);n_=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0));n_/=np.linalg.norm(n_,axis=-1,keepdims=True);n_*=np.sign(n_[...,1:2]+1e-9);c=len(L)//2;q=np.c_[np.zeros(len(X)),np.cumsum(np.hypot(.35,np.diff(Y,axis=1)),1)];q-=q[:,c:c+1];l=np.r_[0,np.cumsum(np.hypot(*np.diff(line,axis=0).T))]
    U=np.stack([np.broadcast_to(l[:,None],X.shape),q],-1)*.5;lo=Y.min(1,keepdims=True);t=(.62+.38*sst(0,1.8,Y-lo))*(1+.10*noise(X,Z,3.,33));C=np.stack([.66*t,.61*t,.53*t,np.full(X.shape,5.)],-1);i=np.arange((len(X)-1)*len(L)).reshape(-1,len(L))[:,:-1];k=r>.3;k=k[:-1,:-1]|k[1:,:-1]|k[:-1,1:]|k[1:,1:];i=i[k];m=len(L);F=np.c_[np.c_[i,i+1,i+m+1],np.c_[i,i+m+1,i+m]].reshape(-1,3)
    return Gd.clean(P.reshape(-1,3),n_.reshape(-1,3),U.reshape(-1,2),C.reshape(-1,4),F)
def channels():
    for i,f in enumerate(SF):
        if SR[i].any():j=np.where(SR[i]>0)[0];m=gorge(f[max(j[0]-4,0):j[-1]+5],float(SW[i][j].max()));save(f'C_bed{i:02d}r',m);print('bare rock',i,len(m[4]))
    n=0
    for i,f in enumerate(SF):
        h=float(SW[i].max());L=np.unique(np.r_[np.linspace(-h-6,-h,9),np.linspace(-h,h,61 if i==0 else max(9,int(h*3)|1)),np.linspace(h,h+6,9)]);w=SW[i][::2]
        for a in range(0,len(f),1600): # 800 m at a time
            q=f[a:a+1601:2]
            if len(q)<4:continue
            m=Gd.strip(q,L,bed,lambda x,z:stream(x,z)[0]<5.2);m=(m[0].copy(),*m[1:]);m[0][:,1]-=.5*sst(.6,.9,rocky(m[0][:,0],m[0][:,2]))+.15*sst(3.8,4.9,stream(m[0][:,0],m[0][:,2])[0]);save(f'C_bed{i:02d}{chr(97+a//1600)}',(*m,banks(m[0][:,0],m[0][:,2])));y=(SG[i]-(3.0 if i==0 else SD[i]-.07))[a:a+1601:4];q=f[a:a+1601:4];save(f'C_water{i:02d}{chr(97+a//1600)}',Gd.flat(q,float(SW[i][a:a+1601].max())+.1,y));n+=len(m[4])
    print('beds',n,'triangles',flush=True)
def bank(): # the bank of earth behind the city wall, and the walk on top of it
    for w,R in enumerate(json.load(open(CY+'ring.json'))):
        R=np.array(R);n=len(R);S=[]
        for i in range(n if w==0 else n-1):
            a,b=R[i],R[(i+1)%n]
            if a[8] or b[8] or math.hypot(a[0]-b[0],a[1]-b[1])>14:continue
            S.append((a,b))
        O=[[],[],[],[],[]];o=0;T_=[1.55,.2,-1.2,-1.75]
        for a,b in S:
            rows=[]
            for r in(a,b):
                x,z,nx,nz,wk,out,bw,inn=r[:8];P=[(q,wk-.05-(.05 if q<-1.5 else 0)) for q in T_]
                if r[9]:P=P[:3]+[(-1.75,wk-.1)]
                for f in(.18,.42,.7,1.):q=-1.75-bw*f;gx,gz=x+nx*q,z+nz*q;P.append((q,wk+(inn-.3-wk)*f+.10*math.sin(x*.7+z*.4+f*5)*(f<1)))
                P.append((-1.75-bw-1.2,inn-1.4));rows.append([(x+nx*q,y,z+nz*q) for q,y in P])
            p=np.array(rows);m=p.shape[1];v=p.reshape(-1,3);t=[]
            for k in range(m-1):t+=[(k,k+m,k+1),(k+1,k+m,k+m+1)]
            t=np.array(t);nn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
            if nn[:,1].sum()<0:t=t[:,::-1];nn=-nn
            vn=np.zeros_like(v)
            for k in range(3):np.add.at(vn,t[:,k],nn)
            vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;g=np.tile(np.r_[0,0,.1,.55,.8,.9,.95,.9,.6],2)+.12*np.sin(v[:,0]*.9+v[:,2]*1.3)
            for q,c in zip(O,(v,vn,v[:,[0,2]]/2,np.c_[np.full(len(v),.3),np.full(len(v),.7),np.zeros(len(v)),np.full(len(v),350.)],t+o)):q.append(c)
            O.append(g) if len(O)<6 else None
            if len(O)==6 and not isinstance(O[5],list):O[5]=[g]
            else:O[5].append(g)
            o+=len(v)
        m=[np.concatenate(q) for q in O];c=(np.floor((m[0][m[4][:,0],0]+4096)/1024)*8+np.floor((m[0][m[4][:,0],2]+5120)/1024)).astype(int)
        for k in np.unique(c):t=m[4][c==k];i,inv=np.unique(t,return_inverse=True);save(f'C_bank{w}{k:02d}',(*[a[i] for a in m[:4]],inv.reshape(-1,3),m[5][i]))
def far(): # hills to the horizon and the river
    x=FX+FD*np.arange(FE);X,Z=np.meshgrid(x,FZ+FD*np.arange(FN));Y=F.copy().astype(float);inn=(X>X0+40)&(X<X0+D*(N-1)-40)&(Z>Z0+40)&(Z<Z0+D*(N-1)-40);dx=np.gradient(Y,FD,axis=1);dz=np.gradient(Y,FD,axis=0);n=np.stack([-dx,np.ones_like(Y),-dz],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);st,rk=Gd.wild(X,Z,Y,dx,dz)
    sa=(1-sst(3.2,5.5,Y))*(np.hypot(dx,dz)<.06);st=st*(1-sa)
    me=np.clip(.55+.9*noise(X,Z,420,41)+.35*noise(X,Z,130,42),0,1)[...,None] # meadows and bare places, as on the nearer ground
    C=((np.array([.48,.42,.33])*(1-me)+np.array([.50,.53,.24])*me)*(1-st[...,None])+np.array([.075,.085,.040])*st[...,None])*(1-rk[...,None])+np.array([.52,.49,.44])*rk[...,None];C=C*(1-sa[...,None])+np.array([.50,.45,.37])*sa[...,None];C=np.concatenate([C,np.full((*Y.shape,1),9.)],-1);h=inn[:-1,:-1]&inn[1:,:-1]&inn[:-1,1:]&inn[1:,1:]
    for a,b,nx,nz,_ in HB:i=int((a-FX)/FD);j=int((b-FZ)/FD);h[j:j+(nz-1)//25,i:i+(nx-1)//25]=True
    Y=Y-9*(inn);i=(np.arange(FN-1)[:,None]*FE+np.arange(FE-1));i=i[~h].ravel();t=np.r_[np.c_[i,i+FE,i+1],np.c_[i+1,i+FE,i+FE+1]]
    save('C_far',Gd.clean(np.stack([X,Y,Z],-1).reshape(-1,3),n.reshape(-1,3),np.stack([X,Z],-1).reshape(-1,2)/9.,C.reshape(-1,4),t));g=np.array([[FX,0,FZ],[-FX,0,FZ],[-FX,0,-FZ],[FX,0,-FZ]],float);print('river cells',int((F<RV).sum()))
    s=np.linspace(-9000,9000,25);A,Q=np.meshgrid(np.linspace(-9000,15990,25),s);k=np.arange(24)[:,None]*25+np.arange(24);k=k.ravel();p=np.c_[A.ravel(),np.full(625,RV),Q.ravel()];save('C_river',(p,np.tile([0,1.,0],(625,1)),p[:,[0,2]]/3,np.tile([.11,.125,.095,353.],(625,1)),np.r_[np.c_[k,k+25,k+1],np.c_[k+1,k+25,k+26]]))
if __name__=='__main__':
    for f in sys.argv[1:] or('tiles','shores','channels','bank','far'):globals()[f]()
