# heads: skin mesh, eyes, lashes, brows, hair cap, knots, braids and beards
from people import *
MO={ # misc atlas rectangles in pixels of a 1024 layer: x,y,w,h (y down)
 'eye':(0,0,256,256),'brow1':(256,0,256,128),'brow2':(256,128,256,128),'lash':(512,0,256,256),'hair':(0,256,1024,512),'beard':(0,768,512,256),'must':(512,768,256,256),'wisp':(768,768,256,256)}
def mr(k,u,v,pad=2):x,y,w,h=MO[k];return np.c_[(x+pad+u*(w-2*pad))/1024,(y+pad+(1-v)*(h-2*pad))/1024]
def sym(d):return {**d}
BO,BY,BM='macrodetails/asian-%s-%s','macrodetails/universal-%s-%s-%smuscle-%sweight',None
def mac(sex,age,mus='average',wt='average',k=1):return {BO%(sex,age):1,BY%(sex,age,mus,wt):k}
E_={'eyes/l-eye-epicanthus-in':.25,'eyes/l-eye-height2-incr':.10,'nose/nose-scale-depth-decr':.10,'forehead/forehead-trans-backward':.15,'head/head-scale-horiz-decr':.18,'eyebrows/eyebrows-trans-up':.35,'eyebrows/eyebrows-angle-up':.25,'mouth/mouth-angles-up':.35,'chin/chin-width-decr':.2,'chin/chin-bones-decr':.4,'nose/nose-scale-horiz-decr':.15,'mouth/mouth-scale-vert-decr':.3}
HEADS={ # key: sex, skin layer, shape, options
 'm0':('M','ym',{**mac('male','young'),'head/head-oval':.5,'nose/nose-width1-decr':.2,'chin/chin-width-decr':.2},dict(beard=1,brow=1)),
 'm1':('M','ym',{**mac('male','young','min','average'),'head/head-rectangular':.35,'chin/chin-width-decr':.15,'nose/nose-hump-incr':.25,'mouth/mouth-scale-horiz-decr':.2},dict(beard=0,brow=2)),
 'm2':('M','mm',{**mac('male','young','max','average',.5),'head/head-square':.30,'cheek/l-cheek-bones-incr':.35,'nose/nose-width3-incr':.15,'forehead/forehead-temple-decr':.2},dict(beard=1,brow=2)),
 'm3':('M','mm',{**mac('male','young','average','min',.6),'head/head-triangular':.25,'cheek/l-cheek-volume-decr':.45,'nose/nose-scale-vert-incr':.25,'eyes/l-eye-bag-incr':.3,'chin/chin-height-incr':.2,'macrodetails/asian-male-old':.25},dict(beard=2,brow=1)),
 'm4':('M','mm',{**mac('male','young','average','max',.45),'head/head-round':.5,'nose/nose-volume-incr':.2},dict(beard=1,brow=1)),
 'o0':('M','om',{**mac('male','old'),'head/head-oval':.4,'cheek/l-cheek-volume-decr':.3,'nose/nose-point-down':.2},dict(beard=3,brow=2,grey=1)),
 'o1':('M','om',{**mac('male','old','min','min',.5),'head/head-rectangular':.3,'nose/nose-hump-incr':.3},dict(beard=3,brow=1,grey=1)),
 'f0':('F','yf',{**mac('female','young'),'head/head-oval':.55,'mouth/mouth-scale-horiz-decr':.2,'chin/chin-width-decr':.25,'nose/nose-scale-horiz-decr':.2},dict(brow=1)),
 'f1':('F','yf',{**mac('female','young','average','max',.35),'head/head-round':.45,'chin/chin-width-decr':.15},dict(brow=1)),
 'f2':('F','mf',{**mac('female','young','max','average',.3),'head/head-oval':.2,'cheek/l-cheek-bones-incr':.3,'eyes/l-eye-bag-incr':.2,'nose/nose-width2-incr':.2},dict(brow=2)),
 'f3':('F','of',{**mac('female','old'),'head/head-oval':.4},dict(brow=1,grey=.7)),
 'c0':('C','ym',{**mac('male','child'),'head/head-round':.2},dict(brow=1,smooth=1)),
 'c1':('C','yf',{**mac('female','child'),'head/head-oval':.2},dict(brow=1,smooth=1))}
CROP=(.63,.18,.37,.68)
def cast(tri,o,d):
    """nearest-far hit distances for many rays from one origin"""
    a,b,c=tri;e1=b-a;e2=c-a;out=np.full(len(d),np.nan)
    for i,q in enumerate(d):
        p=np.cross(q,e2);det=np.einsum('ij,ij->i',e1,p);ok=np.abs(det)>1e-12;inv=np.where(ok,1/np.where(ok,det,1),0);t0=o-a;u=np.einsum('ij,ij->i',t0,p)*inv;r=np.cross(t0,e1);v=(r@q)*inv;t=np.einsum('ij,ij->i',e2,r)*inv;m=ok&(u>=-1e-4)&(v>=-1e-4)&(u+v<=1.0002)&(t>0)
        if m.any():out[i]=t[m].max()
    return out
def build_head(key):
    sex,skin,w,o=HEADS[key];ref=make_body(sex);xr,Jr,_=bind(ref)
    v=shape({**w,**E_});hk=lambda x:np.linalg.norm(joint(x,'head','tail')-joint(x,'neck01'));s=np.linalg.norm(joint(ref,'head','tail')-joint(ref,'neck01'))/hk(v)*(1.03 if sex!='C' else 1.04)
    v=v*s;x,G,P=pose(v,{},{});J=red(G,P);x=x+(Jr[4]-J[4])+np.array([0,.0,0]);J=Jr
    b=x[:13380];W=W21[:13380];hm=W[:,3]+W[:,4]
    keep=hm>.12;reg=A['regions'][:13380]
    q=facesel(keep&(b[:,1]>J[3][1]-.045));sel=(BF[:,None]==0).any()  # noqa
    fi=[i for i,f in enumerate(FV) if (f<13380).all()];fidx=np.array(fi);FUb=FU[fidx];m=(keep&(b[:,1]>J[3][1]-.045))[BF].all(1);q=BF[m];uq=FUb[m]
    # drop mouth cavity, tongue area: faces whose uv lies outside the head island
    uvc=UV[uq].mean(1);ux,uy=uvc[:,0],1-uvc[:,1];ok=(ux>.635)&(uy>.175)&(uy<.86);q=q[ok];uq=uq[ok]
    # the lower border follows the shared neck so that every head fits every body
    e=np.sort(np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]),1);uq2,ct=np.unique(e,axis=0,return_counts=True);bd=np.unique(uq2[ct==1]);bd=bd[(b[bd,1]<J[4][1]-.005)|(b[bd,2]<J[4][2]-.03)]
    xb=xr[:13380];rr=.055 if sex!='C' else .04;dd=cKDTree(b[bd]).query(b)[0];k_=np.clip(dd/rr,0,1);k_=(k_*k_*(3-2*k_))[:,None];used=np.zeros(len(b),bool);used[q.ravel()]=1;b=np.where(used[:,None],xb*(1-k_)+b*k_,b);x=x.copy();x[:13380]=b
    # split at uv seams
    kk={};vi=[];ui=[];Q=np.zeros_like(q)
    for r in range(len(q)):
        for c in range(4):
            z=(q[r,c],uq[r,c])
            if z not in kk:kk[z]=len(vi);vi.append(z[0]);ui.append(z[1])
            Q[r,c]=kk[z]
    vi=np.array(vi);t=tris(Q);n0=normals(b,tris(BF));uv=UV[ui];uv=np.c_[(uv[:,0]-CROP[0])/CROP[2],((1-uv[:,1])-CROP[1])/CROP[3]]
    H=Mesh();WW=np.zeros((len(vi),21));hw=W[vi];WW[:,4]=hw[:,4];WW[:,3]=hw[:,3];WW[:,2]=1-WW[:,3]-WW[:,4]
    aoc=ao(b,tris(BF),5,.8)[vi];H.add(b[vi],t,uv,(1,1,1),skin,9,WW,n=n0[vi],aoc=aoc)
    H.J=J;H.key=key;eyes(H,x,o);tri=(b[q[:,0]],b[q[:,1]],b[q[:,2]]),(b[q[:,0]],b[q[:,2]],b[q[:,3]]);tri=tuple(np.concatenate([tri[0][k],tri[1][k]]) for k in range(3));H.tri=tri;H.x=x
    top=b[vi][:,1].max();ear=b[(W[:,4]>.9)][:,0].max();H.top=top;c=np.array([0,top-.095 if sex!='C' else top-.088,J[4][2]-.004]);H.c=c
    H.grey=o.get('grey',0);H.beardk=o.get('beard',0);return H
def eyes(H,x,o):
    for f,kk,mat,al in(('eyes_low-poly.pack','eye','misc',0),('eyelashes_eyelashes01.pack','lash','misc',1),('eyebrows_eyebrow%03d.pack'%{1:6,2:1}[o['brow']],'brow%d'%o['brow'],'misc',1)):
        p,q,u,uv,r,w=proxy(f,x);kd={};vi=[];ui=[];Q=np.zeros_like(q)
        for a in range(len(q)):
            for c in range(4):
                z=(q[a,c],u[a,c])
                if z not in kd:kd[z]=len(vi);vi.append(z[0]);ui.append(z[1])
                Q[a,c]=kd[z]
        V=p[vi];t=tris(Q);uu=uv[ui];sl=0
        if kk=='lash':V=V+np.array([0,0,.0004])
        if kk.startswith('brow'):V=V+np.array([0,0,.0012]);sl=10
        g=(1,1,1)
        H.add(V,t,mr(kk,uu[:,0],uu[:,1]),g if kk!='eye' else (1,1,1),mat,10 if kk!='eye' else 0,bone='head',rough=.12 if kk=='eye' else .7,keep=1,two=0)
def hline(a,st):  # hairline elevation (deg) by azimuth from the front (deg)
    if st=='m':return np.interp(a,[0,25,48,62,78,92,108,125,150,180],[23,22.5,19,8,-20,2,4,-34,-50,-55])
    if st=='c':return np.interp(a,[0,25,48,62,78,92,108,125,150,180],[21,20.5,17,7,-16,2,4,-34,-50,-55])
    return np.interp(a,[0,25,48,62,78,92,108,125,150,180],[22,21.5,18,7,-18,2,4,-34,-50,-55])
def cap(H,st='m',lift=.0065,N=56,M=12):
    c=H.c;D_=[];ga=np.linspace(-PI,PI,N+1);uvs=[];tt=np.linspace(0,1,M+1)
    for a in ga:
        e0=math.radians(hline(abs(math.degrees(a)),st))
        for t in tt:e=e0+(PI/2-e0)*t;D_.append((math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)))
    D_=np.array(D_);r=cast(H.tri,c,D_);bad=np.isnan(r);r[bad]=np.nanmean(r);T_=np.tile(tt,N+1);R_=r.reshape(N+1,M+1);
    # the hair ignores the ears: limit bumps at the sides
    aa=np.abs(np.degrees(np.repeat(ga,M+1)));el=np.degrees(np.arcsin(D_[:,1]));side=(aa>70)&(aa<130)&(el<22);r=np.where(side,np.minimum(r,.088 if H.c[1]>1.2 else .083),r)
    off=lift*np.minimum(1,T_*7+.12)+.006*np.sin(np.minimum(1,T_)*PI)*(1 if st!='m' else .5);x=c+D_*(r+off)[:,None]
    for _ in range(2):
        g=x.reshape(N+1,M+1,3).copy();s=g.copy();s[1:-1,1:-1]=(g[1:-1,1:-1]*2+g[:-2,1:-1]+g[2:,1:-1]+g[1:-1,:-2]+g[1:-1,2:])/6;s[0,1:-1]=s[-1,1:-1]=(g[1,1:-1]+g[-2,1:-1]+2*g[0,1:-1]+g[0,:-2]+g[0,2:])/6;x=s.reshape(-1,3)
    idx=lambda i,j:i*(M+1)+j;t=np.array([z for i in range(N) for j in range(M) for z in((idx(i,j),idx(i+1,j),idx(i+1,j+1)),(idx(i,j),idx(i+1,j+1),idx(i,j+1)))])
    n=normals(x,t);n[idx(np.arange(N+1),M)]=[0,1,0];n=(n+0);
    if (n*(x-c)).sum()<0:t=t[:,::-1];n=-n
    if st=='m' or st=='c0':u=np.repeat(ga,M+1)/PI/2*3+T_*0+.02*np.repeat(np.random.default_rng(2).normal(size=N+1),M+1);v=1-T_*.92
    else: # combed back from the centre parting to the nape
        pole=np.array([0,-.35,-.94]);pole/=np.linalg.norm(pole);dv=D_-np.outer(D_@pole,pole);up=np.array([0,1,0])-pole*pole[1];up/=np.linalg.norm(up);rt=np.cross(up,pole);an=np.arctan2(dv@rt,dv@up);u=an/PI*3.2;v=1-np.minimum(1,T_*3)*.5-.35*np.clip(np.arccos(np.clip(D_@pole,-1,1))/PI,0,1)*np.minimum(1,T_*4)
    H.add(x,t,mr('hair',(u*.31)%1 if 0 else np.clip(.5+u*.155,0,1),np.clip(v,0,1)),(1,1,1),'misc',10,bone='head',rough=.5,n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9),aoc=np.clip(.55+T_*2.2,.55,1)*np.where(side,.8,1))
    H.capx=x.reshape(N+1,M+1,3)
    if st!='m':  # parting
        P=[c+np.array([0,math.sin(math.radians(e)),math.cos(math.radians(e))])*(cast(H.tri,c,np.array([[0,math.sin(math.radians(e)),math.cos(math.radians(e))]]))[0]+lift+.0062) for e in np.linspace(hline(0,st)+1,96,9)];V=np.array([p+np.array([s*.0009,0,0]) for p in P for s in(-1,1)]);T2=[(2*i,2*i+1,2*i+3) for i in range(8)]+[(2*i,2*i+3,2*i+2) for i in range(8)];T2=np.array(T2);nn=normals(V,T2)
        if nn[:,1].sum()<0:T2=T2[:,::-1]
        H.add(V,T2,np.zeros((len(V),2)),(.40,.29,.22),'plain',9,bone='head',keep=1)
def lathe(H,c,prof,k,axis=(0,1,0),mat='misc',rect='hair',col=(1,1,1),slot=10,sq=(1,1),rough=.5,aoc=1,urep=1):
    y=np.asarray(axis,float);y/=np.linalg.norm(y);x=np.cross(y,[0,0,1.]);x/=np.linalg.norm(x);z=np.cross(x,y);V=[];U=[]
    for j,(r,h) in enumerate(prof):
        for i in range(k+1):a=i/k*2*PI;V.append(np.asarray(c)+x*math.cos(a)*r*sq[0]+z*math.sin(a)*r*sq[1]+y*h);U.append((i/k,j/(len(prof)-1)))
    t=np.array([z_ for j in range(len(prof)-1) for i in range(k) for z_ in((j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1),(j*(k+1)+i,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i))]);V=np.array(V);U=np.array(U);n=normals(V,t)
    if ((V-V.mean(0))*n).sum()<0:t=t[:,::-1]
    H.add(V,t,mr(rect,U[:,0]*.4+.2,.05+U[:,1]*.75) if rect else U,col,mat,slot,bone='head',rough=rough,aoc=np.full(len(V),aoc))
def topknot(H,cover=0):
    c=H.c+np.array([0,H.top-H.c[1]-.002,-.012]);lathe(H,c,[(.026,-.004),(.020,.006),(.0165,.014),(.0205,.026),(.022,.040),(.018,.052),(.009,.058),(0,.0595)],12);lathe(H,c,[(.0175,.010),(.0185,.0135),(.0175,.017)],12,mat='plain',rect=None,col=(.08,.07,.07),slot=0)
def bun(H,pin=(.80,.78,.74)):
    c=np.array([0,H.J[4][1]+.022,H.c[2]-.098]);
    # coiled knot
    V=[];pts=[(math.cos(a)*.026*(1-.12*a/12),math.sin(a)*.019-.003*a/6,-.012+.0035*a/2) for a in np.linspace(0,4*PI,40)];p=np.array([[x,y,-z*.6] for x,y,z in pts])+c;v,t,u=tube(p,np.interp(np.linspace(0,1,40),[0,.1,.9,1],[.012,.0175,.0165,.008]),8);H.add(v,t,mr('hair',u[:,0]*.3+.3,.1+(u[:,1]*5%1)*.7),(1,1,1),'misc',10,bone='head',rough=.5,aoc=ao(v,t))
    if pin is not None:
        v,t,u=tube([c+np.array([x,0,-.004]) for x in(-.072,-.06,.06,.068,.076)],[.0035,.0032,.0032,.0055,.002],7);H.add(v,t,u,pin,'metal',0,bone='head',rough=.3,keep=1)
def braid(H,L=.36,rib=(.62,.10,.13)):
    b0=np.array([0,H.J[4][1]+.01,H.c[2]-.088]);n=46;s=np.linspace(0,1,n);y=b0[1]-s*L;z=b0[2]-.02-.045*np.minimum(1,s*3)
    B_=H.x[:13380];B_=B_[np.abs(B_[:,0])<.02];y=y+.05*(1-np.clip(s/.4,0,1));zs=np.array([B_[np.abs(B_[:,1]-q)<.014][:,2].min() for q in y]);w=np.clip(s/.42,0,1);w=w*w*(3-2*w);z=(1-w)*(zs-.011)+w*z # lies on the nape, then hangs
    bn=['head','chest'];
    for k in range(3):
        a=s*L/.030*PI+k*2*PI/3;w=.0125*(1-.45*s);p=np.c_[np.sin(a)*w*1.15,y,z+np.sin(2*a)*w*.55];v,t,u=tube(p,.0125*(1-.45*s),7);W=np.zeros((len(v),21));f=np.clip((b0[1]+.02-v[:,1])/.12,0,1);W[:,4]=1-f;W[:,2]=f;H.add(v,t,mr('hair',u[:,0]*.25+.2+k*.2,.1+(u[:,1]*9%1)*.7),(1,1,1),'misc',10,W,rough=.5,aoc=ao(v,t))
    y1=b0[1]-L;R=[];
    for sd in(-1,1):
        V=np.array([[sd*.004+sd*f*.018+q*.013,y1+.02-f*.14,b0[2]-.066-.004*sd*f] for f in np.linspace(0,1,6) for q in(-1,1)]);T_=np.array([z_ for i in range(5) for z_ in((2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2))]);H.add(V,T_,V[:,:2],rib,'cloth',0,bone='chest',two=1,keep=1)
def beard(H,k):
    """k 1 short, 2 full, 3 long and white"""
    J_=lambda n,e='head':joint(H.xx,n,e);x=H.x;b=x[:13380];
    lip=joint(x,'oris05','tail');ch=b[np.argmin(np.where((np.abs(b[:,0])<.004)&(W21[:13380,4]>.5)&(b[:,2]>H.J[4][2]+.05),b[:,1],9))];up=joint(x,'oris06','tail')
    P=joint(x,'jaw','tail');rg=np.random.default_rng(int(H.key[1])+5);tri=H.tri
    def surf(dx,dy,base):
        o=np.array([base[0]+dx,base[1]+dy,base[2]-.08]);t=cast(tri,o,np.array([[0,0,1.]]))[0];return o+np.array([0,0,(t if t==t else .08)])
    cards=[];L={1:.030,2:.055,3:.13}[k]
    lipy=lip[1];chy=ch[1]
    N_={1:13,2:19,3:21}[k]
    for i in range(N_):
        f=(i/(N_-1)-.5)*2;dx=f*{1:.017,2:.030,3:.028}[k]
        for row in range(2 if k>1 else 2):
            yy=chy+.011+row*.009+abs(f)**2*(.010 if k==1 else .026);p=surf(dx,yy-ch[1],np.array([0,ch[1],ch[2]]));l=L*(1-.55*abs(f)**1.6)*rg.uniform(.8,1.15)*(1-.25*row);d0=np.array([f*.25,-.55,.8]);d1=np.array([f*.10-(f*.35 if k==3 else 0),-1,.10 if k<3 else -.02]);d1/=np.linalg.norm(d1);p=p-np.array([0,0,.002]);cards.append((p,d0,d1,l,.0075+.002*(k>1),'beard',rg.uniform(0,.8)))
    for sd in(-1,1):
        for i in range(6 if k<3 else 7):
            f=i/5;p=surf(sd*(.004+f*.018),up[1]+.0065-f*.003-ch[1],np.array([0,ch[1],ch[2]]));d0=np.array([sd*.75,-.45,.35]);d1=np.array([sd*(.55-.1*k),-.85,.02]);d1/=np.linalg.norm(d1);cards.append((p,d0,d1,(.012+.010*f)*(1+.35*(k>1)+.5*(k>2)),.0055,'must',rg.uniform(0,.7)))
    if k==2:
        for sd in(-1,1):
            for i in range(10):
                f=i/9;p=surf(sd*(.030+f*.026),.016+f*.034,np.array([0,ch[1],ch[2]]));d0=np.array([sd*.6,-.8,.2]);d1=np.array([-sd*.15,-1,.1]);cards.append((p,d0,d1/np.linalg.norm(d1),.017*(1-.45*f),.006,'beard',rg.uniform(0,.8)))
    V=[];T_=[];U=[];g=.0 if k<3 else 1
    for p,d0,d1,l,w,rc,u0 in cards:
        d0=d0/np.linalg.norm(d0);s=np.cross(d0,[0,0,1.]);s=np.array([1.,0,0])*.9+s*.1;s/=np.linalg.norm(s);k0=len(V);n=4
        if rc=='must':s=np.cross(d1,[0,0,1.]);s/=np.linalg.norm(s)
        q=p-d0*.002
        for i in range(n+1):
            f=i/n
            for e in(-1,1):V.append(q+s*e*w*(1-.35*f));U.append(mr(rc,np.array([u0+(.0 if e<0 else .2)]),np.array([1-f]))[0])
            d=d0*(1-f)**2+d1*(1-(1-f)**2);q=q+d/np.linalg.norm(d)*l/n
        for i in range(n):a=k0+2*i;T_+=[(a,a+1,a+3),(a,a+3,a+2)]
    V=np.array(V);T_=np.array(T_);n=V-np.array([0,H.J[4][1]+.03,H.J[4][2]]);n/=np.linalg.norm(n,axis=1,keepdims=True);H.add(V,T_,np.array(U),(1,1,1),'misc',10,bone='head',rough=.6,n=n,keep=1)
