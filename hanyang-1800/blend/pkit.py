import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# building kit for the palace halls: bracket sets, lattice, doors, two-storey roofs, terraces, throne
from pavilion import *;from pavilion import AR
import pbr
AR.update(json.load(open(ROOT+'/blend/art2.json')))
CEL='#5d8a74';CELD='#466f5c';GR='#e9e3d8';WOOD=(PAINT,RED);TI=.26 # tier height
def art(m,a,b,c,d,key,tint='#ffffff',seg=.6): # a b c d counter-clockwise, a = lower left of the picture
    u0,v0,u1,v1=AR[key];m.quad(a,b,c,d,(HART,tint),uv=(u0,v1,u1,v0),seg=seg)
def strip(m,x0,x1,y0,y1,z,key,per,sg=1): # repeating painted band on a face looking along sg*z
    u0,v0,u1,v1=AR[key];n=max(1,int(round((x1-x0)/per)));xs=np.linspace(x0,x1,n+1)
    for a,b in zip(xs[:-1],xs[1:]):
        if sg<0:a,b=b,a
        m.quad([a,y0,z],[b,y0,z],[b,y1,z],[a,y1,z],(HART,'#ffffff'),uv=(u0,v1,u1,v0),seg=1.2)
# ---- painted boards of a bracket set
def board(m,q,th,key,ref,shift=0,z0=None,edge=(PAINT,'#b4553c')): # outline (x,y); faces +-z; paint taken from the drawing of ref
    q=np.asarray(q,float);n=len(q);lo,hi=ref.min(0),ref.max(0);u0,v0,u1,v1=AR[key];X=q[:,0]+shift;U=np.c_[u0+(u1-u0)*np.clip((X-lo[0])/(hi[0]-lo[0]),0,1),v1+(v0-v1)*np.clip((q[:,1]-lo[1])/(hi[1]-lo[1]),0,1)];t=earcut(q);a,b=(th/2,-th/2) if z0 is None else z0
    for z,sg in((a,1),(b,-1)):
        if z0 is not None and abs(z)<1e-9:continue
        m.add(np.c_[q,np.full(n,z)],np.tile([0,0,sg],(n,1)),U,t if sg>0 else t[:,::-1],(HART,'#ffffff'))
    e=np.roll(q,-1,0)-q;l=np.linalg.norm(e,axis=1);nn=np.c_[e[:,1],-e[:,0]]/np.maximum(l,1e-9)[:,None];vn=nn+np.roll(nn,1,0);vn/=np.maximum(np.linalg.norm(vn,axis=1,keepdims=True),1e-9);L=np.r_[0,np.cumsum(l)];Q=np.r_[q,q[:1]];V=np.r_[vn,vn[:1]]
    G=np.stack([np.c_[Q,np.full(n+1,a)],np.c_[Q,np.full(n+1,b)]],1);N=np.stack([np.c_[V,np.zeros(n+1)]]*2,1);Uu=np.stack([np.stack([L]*2,1),np.tile([0,abs(a-b)],(n+1,1))],-1);i=np.arange(n)*2;T_=np.r_[np.c_[i,i+1,i+3],np.c_[i,i+3,i+2]];m.add(G.reshape(-1,3),N.reshape(-1,3),Uu.reshape(-1,2),T_,edge)
def soro(m,x,y,z,s=.17,h=.09,mat=(PAINT,RED)): # small bearing block with a tapered foot
    a,b=s/2,s*.34;P=[];N=[];T_=[];
    def f(q,n):
        k=len(P);P.extend(q);N.extend([n]*4);T_.extend([[k,k+1,k+2],[k,k+2,k+3]])
    for r in range(4):
        R=rotm(r*PI/2);g=lambda v:(R@np.array(v)).tolist();n=g((0,0,1));n2=g((0,-.35,.94))
        f([g((-a,h*.45,a)),g((a,h*.45,a)),g((a,h,a)),g((-a,h,a))],n);f([g((-b,0,b)),g((b,0,b)),g((a,h*.45,a)),g((-a,h*.45,a))],n2)
    P=np.array(P)+[x,y,z];m.add(P,N,np.c_[P[:,0]+P[:,2],P[:,1]],T_,mat)
def outset(m,n,e=.30): # the half of a bracket set outside the wall
    m.lathe([(.16,0),(.24,.10),(.24,.17)],(PAINT,GRN),4) if 0 else soro(m,0,0,0,.42,.17,(PAINT,GRN));W_=.12
    for k in range(n+1):
        y=.15+k*TI;L=e*min(k+1,n);kind=3 if k==n else(1 if k<n-1 or n==1 else 2);m.push(0,y,0,-PI/2);q=pbr.salout(L if k<n else L+.04,kind);board(m,q,W_,'salb' if kind==2 else 'sal',pbr.SAL[kind if kind!=3 else 1],.6-L);m.pop()
        for j in range(0,k+1):
            r=k-j
            if r>1 or(j==n and r>0):continue
            h=.36 if r==0 else .50;c=pbr.CHAM(h);z=j*e;m.push(0,y,z)
            board(m,c*[1,1] ,.11,'cham' if (k+j)%2==0 else 'chamb',pbr.CHAM(h),0,z0=(.055,0) if j==0 else None);m.pop()
            for x in(-h+.09,h-.09)+(()if r else()):soro(m,x,y+.17,z)
        if k<n:soro(m,0,y+.17,e*(k+1),mat=(PAINT,GRN))
def inset(m,n,e=.30): # the half inside; built toward +z as well, placed turned round
    soro(m,0,0,0,.42,.17,(PAINT,GRN))
    for k in range(n+1):
        y=.15+k*TI;L=e*min(k+1,n);m.push(0,y,0,-PI/2);board(m,pbr.salin(L),.12,'sal',pbr.SAL[1],-.2);m.pop()
        for j in range(0,k+1):
            r=k-j
            if r>1 or(j==n and r>0):continue
            h=.36 if r==0 else .50;c=pbr.CHAM(h);z=j*e;m.push(0,y,z);board(m,c,.11,'chamb' if (k+j)%2==0 else 'cham',c,0,z0=(.055,0) if j==0 else None);m.pop()
            for x in(-h+.09,h-.09):soro(m,x,y+.17,z)
def dapo(m,sides,yc,n,e=.30,sp=1.15,inner=True,corner=True,only=False): # sides: (yaw, column positions, distance of the wall line). returns purlin axis height
    lod=m.lod;yp=yc+.20;H=.15+(n+1)*TI;yax=yp+H+.02+.14;PO=proto(lambda q:outset(q,n,e),'set_o%d'%n);PI_=proto(lambda q:inset(q,n,e),'set_i%d'%n);To=[];Oo=[];Ti=[];Oi=[]
    for a,X,off in sides:
        m.push(0,0,0,a);x0,x1=X[0],X[-1];m.box(x0-.32,yc,off-.21,x1+.32,yp,off+.21,(PAINT,GRN),.012,.8,ax=0);strip(m,x0-.32,x1+.32,yc+.012,yp-.012,off+.2125,'pb',3.2);inner and strip(m,x0+.3,x1-.3,yc+.012,yp-.012,off-.2125,'pb',3.2,-1)
        xs=[]
        for p,q in zip(X[:-1],X[1:]):k=max(1,int(round((q-p)/sp)));xs+=[p+(q-p)*i/k for i in range(k)]
        xs.append(x1);A,O=m.st[-1]
        if lod:
            for p,q in zip(X[:-1],X[1:]):
                k=max(1,int(round((q-p)/(sp*8))));u0,v0,u1,v1=AR['dfar'];m.quad([p,yp,off+.12],[q,yp,off+.12],[q,yp+H,off+n*e+.12],[p,yp+H,off+n*e+.12],(HART,'#ffffff'),uv=(u0,v1,u0+(u1-u0)*min(1,(q-p)/sp/8),v0),seg=2)
        else:
            for x in(X if only else xs):To.append(A);Oo.append(A@np.array([x,yp,off])+O)
            if inner:
                for x in(X if only else xs)[1:-1]:Ti.append(A@rotm(PI));Oi.append(A@np.array([x,yp,off])+O)
            for p,q in zip(xs[:-1],xs[1:]): # painted boards between the sets
                art(m,[p,yp,off+.012],[q,yp,off+.012],[q,yp+H,off+.012],[p,yp+H,off+.012],'pob',seg=1);art(m,[q,yp,off-.012],[p,yp,off-.012],[p,yp+H,off-.012],[q,yp+H,off-.012],'pob',seg=1) if inner else None
        o=off+n*e;m.box(x0-n*e-.55,yp+H-.03,o-.055,x1+n*e+.55,yp+H+.06,o+.055,(PAINT,RED),.006,1,ax=0);m.tube([[x0-n*e-.65,yax,o],[x1+n*e+.65,yax,o]],.14,(PAINT,GRN),14 if not lod else 6,seg=1.)
        for x in(x0,x1):
            pass
        if not lod: # painted sleeves on the purlin
            for p,q in zip(X[:-1],X[1:]):strip(m,p+.1,q-.1,yax-.07,yax+.07,o+.142,'purlin',q-p)
        m.box(x0,yp+H-.02,off-.06,x1,yp+H+.42,off+.06,(PAINT,GRN),.008,1,ax=0);m.pop()
        if corner and not lod:
            for x,s in((x1,1),):
                m.push(0,0,0,a);A2,O2=m.st[-1];R=A2@rotm(PI/4);To.append(R@np.diag([.8,1,1.414]));Oo.append(A2@np.array([x,yp,off])+O2);m.pop()
    if To:m.scatter(PO,np.array(To),np.array(Oo),tint=.05)
    if Ti:m.scatter(PI_,np.array(Ti),np.array(Oi),tint=.05)
    return yax
# ---- lattice and doors
def bars(m,S,z,w,dp,mat): # many thin bars at once. S: (k,4) x0 y0 x1 y1; front face at z+dp, back open
    S=np.asarray(S,float)
    if not len(S):return
    a,b=S[:,:2],S[:,2:];d=b-a;l=np.linalg.norm(d,axis=1);d/=l[:,None];s=np.c_[-d[:,1],d[:,0]]*w/2;k=len(S);P=np.empty((k,12,3));N=np.empty((k,12,3));U=np.empty((k,12,2));z1=z+dp
    c=[(a-s,z1),(b-s,z1),(b+s,z1),(a+s,z1),(a+s,z1),(b+s,z1),(b+s,z),(a+s,z),(b-s,z1),(a-s,z1),(a-s,z),(b-s,z)];o=m.rg.random((k,2))
    for i,(q,zz) in enumerate(c):P[:,i,:2]=q;P[:,i,2]=zz;f=i//4;N[:,i]=[0,0,1] if f==0 else np.c_[s if f==1 else -s,np.zeros(k)]/(w/2);U[:,i,0]=o[:,0]+(i%4 in(2,3))*w/1.5;U[:,i,1]=o[:,1]+np.where(i%4 in(1,2),l,0)/1.5
    t=np.array([[0,1,2],[0,2,3],[4,5,6],[4,6,7],[8,9,10],[8,10,11]]);m.add(P.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),(t[None]+np.arange(k)[:,None,None]*12).reshape(-1,3),mat)
def lattice(m,x0,y0,x1,y1,z,kind,mat,p=.115,w=.017,dp=.03): # z: paper plane; bars stand in front of it
    S=[];W,H=x1-x0,y1-y0
    if kind=='diag':
        for sg in(1,-1):
            for c in np.arange(-H+p*.5,W,p*1.414): # x = c + t
                t0,t1=max(0,-c),min(H,W-c)
                if t1-t0>.02:S.append((x0+c+t0,y0+t0,x0+c+t1,y0+t1) if sg>0 else(x0+W-c-t0,y0+t0,x0+W-c-t1,y0+t1))
    elif kind=='sq':
        nx=max(1,round(W/p));ny=max(1,round(H/p));S=[(x0+W*i/nx,y0,x0+W*i/nx,y1) for i in range(1,nx)]+[(x0,y0+H*i/ny,x1,y0+H*i/ny) for i in range(1,ny)]
    else: # upright bars with three groups of cross bars
        nx=max(2,round(W/(p*.72)));S=[(x0+W*i/nx,y0,x0+W*i/nx,y1) for i in range(1,nx)];g=[.07,.5,.93] if H>.9 else [.2,.8]
        for c in g:S+=[(x0,y0+H*c+o,x1,y0+H*c+o) for o in(-.055,0,.055)]
    bars(m,S,z,w,dp,mat);paper(m,x0,y0,x1,y1,z);return S
def paper(m,x0,y0,x1,y1,z,seg=.42):
    c=(HANJI,'#f3ead2');m.quad([x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z],c,seg=seg);m.quad([x1,y0,z-.009],[x0,y0,z-.009],[x0,y1,z-.009],[x1,y1,z-.009],c,seg=seg)
def leaf(m,w,h,kind='diag',low=.62,col=CEL,flowers=False,panel=True): # one door leaf, hinge edge at x=0, foot at y=0, outside +z
    f=(PAINT,col);fd=(PAINT,CELD);s=.085
    if m.lod:art(m,[0,0,.0],[w,0,.0],[w,h,.0],[0,h,.0],'leaf',seg=2);m.quad([w,0,-.01],[0,0,-.01],[0,h,-.01],[w,h,-.01],(HANJI,'#cfc6a8'),seg=2);return
    for x in(0,w-s):m.box(x+.003,0,-.028,x+s-.003,h,.028,f,.006,.5)
    for y,hh in((0,.09),(low-.045,.09),(h-.09,.09)) if low>.2 else ((0,.09),(h-.09,.09)):m.box(s,y,-.026,w-s,y+hh,.026,f,.005,.5,ax=0)
    if low>.2:
        m.box(s,.09,-.010,w-s,low-.045,.010,fd,.002,.4)
        if panel:a=min(w-2*s,low-.14)-.02;cx=w/2;cy=(.09+low-.045)/2;art(m,[cx-a/2,cy-a/2,.012],[cx+a/2,cy-a/2,.012],[cx+a/2,cy+a/2,.012],[cx-a/2,cy+a/2,.012],'panel',seg=1)
    S=lattice(m,s,low+.045,w-s,h-.09,-.006,kind,f)
    if flowers and kind=='diag':
        p=.115*1.414;H=h-.09-low-.045;W=w-2*s;F=[]
        for i in np.arange(-40,40):
            for j in np.arange(-40,40):
                c1=-H+.115*.5+i*p;c2=-H+.115*.5+j*p;t=(W-c2-c1)/2;x=c1+t # crossing of both families
                if .02<t<H-.02 and .02<x<W-.02:F.append((s+x,low+.045+t,.024))
        def ros(q):
            for i in range(6):a=i*PI/3;q.lathe([(0,.006),(.012,.005),(.0155,0)],(PAINT,['#b5483a','#d9b34e'][i%2] if 0 else '#c06a4a'),6,.019*math.cos(a),0,.019*math.sin(a))
            q.lathe([(0,.010),(.009,.006),(.011,0)],(PAINT,'#e2c46a'),6)
        F=np.array(F);
        if len(F):m.scatter(proto(ros),np.tile(rotm(0,PI/2),(len(F),1,1)),F,tint=.1)
def fittings(m,x,y,z): # iron ring handle
    m.push(x,y,z);m.lathe([(0,.012),(.03,.010),(.036,0)],(BRONZE,'#5a5048'),10) if 0 else None;a=np.linspace(0,2*PI,15);m.tube(np.c_[np.sin(a)*.045,-.045+np.cos(a)*.045,np.full(15,.022)],.006,(BRONZE,'#6a6058'),5,cap=False);m.box(-.03,-.03,0,.03,.03,.010,(BRONZE,'#6a6058'),.003);m.pop()
def planks(m,w,h,col=RED): # heavy board leaf of a gate, hinge at x=0
    n=max(3,int(round(w/.24)));d=w/n
    if m.lod:m.box(0,0,-.05,w,h,.05,(PAINT,col),0,2);return
    for i in range(n):m.box(i*d+.002,0,-.035+m.rg.normal(0,.0015),(i+1)*d-.002,h,.035,(PAINT,lin(col)*m.rg.uniform(.9,1.06)),.005,.6,ax=1)
    for y in(.25,h*.5,h-.25):m.box(.02,y-.07,-.085,w-.02,y+.07,-.035,(PAINT,REDD),.008,.6,ax=0)
    nl=proto(lambda q:q.lathe([(0,.022),(.016,.018),(.026,.008),(.030,0)],(BRONZE,'#5c524a'),9),'nail');O=[((i+.5)*d,y,.035) for i in range(n) for y in(.25,h*.5,h-.25)];m.scatter(nl,np.tile(rotm(0,PI/2),(len(O),1,1)),np.array(O))
    for y in(.12,h-.12):m.box(0,y-.05,.034,w*.7,y+.05,.041,(BRONZE,'#5c524a'),.002,.6,ax=0)
def hwabang(m,x0,x1,y0,y1,z,rg,sg=1): # square granite blocks set in white lime
    m.box(x0,y0,z-.10,x1,y1,z+.10,(LIME,'#e9e2d2'),.004,.6,ax=0)
    if m.lod:m.quad(*([[x0,y0,z+.105],[x1,y0,z+.105],[x1,y1,z+.105],[x0,y1,z+.105]]),(STONE,'#cbbcae'),seg=2);return
    def blk(q):q.box(-.5,-.5,0,.5,.5,.05,(GRAN,'#dccdc0'),.012,2,skip='z-')
    s=.30;ny=max(1,int(round((y1-y0)/s)));hy=(y1-y0)/ny;O=[];T_=[];C=[]
    for j in range(ny):
        n=max(1,int(round((x1-x0)/.34)));w=(x1-x0)/n
        for i in range(n):
            a=x0+(i+.5)*w;O.append((a+rg.normal(0,.006),y0+(j+.5)*hy+rg.normal(0,.004),z+sg*.085));T_.append((rotm(0 if sg>0 else PI,0,rg.normal(0,.01))@np.diag([w-.05+rg.normal(0,.012),hy-.045+rg.normal(0,.01),1])));k=rg.uniform(.78,1.1);C.append((k,k*rg.uniform(.95,1.02),k*rg.uniform(.90,1.02)))
    m.scatter(proto(blk),np.array(T_),np.array(O),tint=.02,cols=np.array(C))
def fill(m,X,Y,style,rg,z=0,kind='diag',nl=4,tr=.62,low=.62,flowers=False,open_=0,inz=-1): # one bay between columns: X=(x0,x1) clear width, Y=(floor, underside of the head beam). outside = +z
    x0,x1=X;y0,y1=Y;f=(PAINT,CELD);r=(PAINT,REDD);lod=m.lod
    if style=='none':return
    for x in(x0,x1-.13):m.box(x,y0,z-.075,x+.13,y1,z+.075,r,.008,.6) # jambs
    a,b=x0+.13,x1-.13
    if style in('door','win','bars'):
        m.box(a,y0-.02,z-.09,b,y0+.10,z+.09,r,.01,.6,ax=0);yt=y1-tr if tr else y1
        if tr:
            m.box(a,yt-.11,z-.075,b,yt,z+.075,r,.008,.6,ax=0);k=max(1,round((b-a)/1.2))
            for i in range(k):
                p,q=a+(b-a)*i/k,a+(b-a)*(i+1)/k
                if lod:m.quad([p,yt,z],[q,yt,z],[q,y1,z],[p,y1,z],(PAINT,'#9aa88e'),seg=2)
                else:
                    for c in(p,q-.05):m.box(c,yt,z-.03,c+.05,y1,z+.03,f,.004,.6)
                    lattice(m,p+.05,yt+.02,q-.05,y1-.02,z-.004,'sq' if style!='bars' else 'diag',f,p=.10)
            yt-=.11
    if style=='door':
        w=(b-a)/nl;h=yt-y0-.105
        for i in range(nl):
            left=i<nl/2;j=i if left else nl-1-i
            if open_: # folded back to the jambs, inside the hall
                m.push(a+.03+.07*j if left else b-.03-.07*j,y0+.10,z+inz*.06,(PI/2+.04 if inz<0 else -PI/2-.04) if left else (-PI/2-.04 if inz<0 else PI/2+.04));m.push(0 if left else -w,0,0) if 0 else None;
                if not left:m.push(0,0,0,PI)
                leaf(m,w-.008,h,kind,low,flowers=flowers)
                if not left:m.pop()
                m.pop()
            else:
                m.push(a+i*w+.004,y0+.105,z);leaf(m,w-.008,h,kind,low,flowers=flowers);
                if not lod and i in(nl//2-1,nl//2):fittings(m,.05 if i==nl//2 else w-.06,1.05,.03)
                m.pop()
        if not open_:m.solid(x0,z-.1,x1,z+.1,y0-1,y1)
        else:m.solid(x0,z-.1,a+.1,z+.1,y0-1,y1);m.solid(b-.1,z-.1,x1,z+.1,y0-1,y1)
    elif style=='win':
        sl=y0+.95;m.box(a,sl-.12,z-.085,b,sl,z+.085,r,.01,.6,ax=0);k=max(2,round((b-a)/.85))
        for i in range(k):
            p,q=a+(b-a)*i/k,a+(b-a)*(i+1)/k;m.box(p,y0+.10,z-.05,p+.09,sl-.12,z+.05,r,.006,.6);m.box(p+.09,y0+.10,z-.02,q,sl-.12,z+.02,(PAINT,CELD),.003,.5,ax=0)
            if not lod:
                for sg in(1,-1):
                    c=[[p+.17,y0+.20,z+sg*.022],[q-.08,y0+.20,z+sg*.022],[q-.08,sl-.22,z+sg*.022],[p+.17,sl-.22,z+sg*.022]];c=c if sg>0 else [c[1],c[0],c[3],c[2]];m.quad(*c,(PAINT,'#7a2c1e'),seg=1)
        w=(b-a)/nl
        for i in range(nl):
            m.push(a+i*w+.004,sl+.005,z);leaf(m,w-.008,yt-sl-.01,kind,.045,panel=False);m.pop()
        m.solid(x0,z-.1,x1,z+.1,y0-1,y1)
    elif style=='wall':
        t=y0+min(1.25,(y1-y0)*.42);hwabang(m,a,b,y0-.02,t,z,rg);m.box(a,t,z-.08,b,t+.12,z+.08,r,.008,.6,ax=0);m.box(a,t+.12,z-.055,b,y1,z+.055,(LIME,'#efe8d6'),.003,.6);yy=t+(y1-t)*.55
        m.box(a,yy,z-.075,b,yy+.12,z+.075,r,.008,.6,ax=0);xm=(a+b)/2;m.box(xm-.06,t+.12,z-.07,xm+.06,yy,z+.07,r,.006,.6);m.solid(x0,z-.12,x1,z+.12,y0-1,y1)
    elif style=='plank': # gate leaves with arrow bars above
        yt=y1-.75 if y1-y0>3.6 else y1-.45;m.box(a,yt-.16,z-.10,b,yt,z+.10,r,.01,.6,ax=0);k=int(round((b-a)/.17))
        if lod:m.quad([a,yt,z],[b,yt,z],[b,y1,z],[a,y1,z],(PAINT,'#5a2418'),seg=2)
        else:
            for i in range(k):x=a+(i+.5)/k*(b-a);m.box(x-.026,yt,z-.026,x+.026,y1-.02,z+.026,WOOD,.004,.8)
            m.box(a,(yt+y1)/2-.03,z-.035,b,(yt+y1)/2+.03,z+.035,r,.004,.8,ax=0)
        m.box(a,y0-.02,z-.12,b,y0+.12 if not open_ else y0+.03,z+.12,r,.012,.6,ax=0);w=(b-a)/2;h=yt-.16-y0-.14
        for sd in(0,1):
            if open_:m.push(a+.04 if not sd else b-.04,y0+.12,z-.06,PI/2+.06 if not sd else PI/2-.06);planks(m,w-.02,h);m.pop();q=(a if not sd else b);m.solid(q-.12,z-w,q+.12,z,y0-1,y1)
            else:
                m.push(a+.004 if not sd else a+w+.004,y0+.13,z);planks(m,w-.008,h);m.pop()
        if not open_:m.solid(x0,z-.12,x1,z+.12,y0-1,y1)
# ---- roofs
class PRoof(Roof):
    cut=None
    def row(s,c,sg,side,n=26):
        if not side:
            t=s.A-abs(c);top=0 if not s.H or t>=s.H else s.B-t
            if s.cut:top=max(top,s.B-s.cut)
            if s.B-top<.12:return None
            z=np.linspace(s.B,max(top,.04),n)*sg;return s.S(np.full(n,c),z,np.abs(z)/s.B)
        t=s.B-abs(c);top=min(s.H,t,s.cut or 99)
        if top<.12:return None
        d=np.linspace(0,top,n);return s.S((s.A-d)*sg,np.full(n,c),(s.B-d)/s.B)
    def deck(s,dy,mat,dn=True,nz=9):
        if not s.cut:return Roof.deck(s,dy,mat,dn,nz)
        m=s.m
        for side in(0,1):
            A,B=(s.A,s.B) if not side else(s.B,s.A)
            for sg in(1,-1):
                nx=max(6,int(2*A/.6));u=np.linspace(-1,1,nx+1);v=np.linspace(0,s.cut,6);T=np.tile(v,(nx+1,1));L=u[:,None]*(A-T);O=(B-T)*sg;X,Z=(L,O) if not side else(O,L);P=s.S(X,Z,1-T/s.B);P[...,1]+=dy;f=(sg>0)==dn;m.grid(P,np.stack([X,Z],-1)/SC[mat[0]],mat,flip=not f if side else f) if 0 else s._dk(P,X,Z,mat,dn)
    def _dk(s,P,X,Z,mat,dn):
        n=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]);s.m.grid(P,np.stack([X,Z],-1)/SC[mat[0]],mat,flip=(n[1]>0)==dn)
def nomaru(r,b=.30): # a crest without a main ridge: bent tiles run over the top (queen's and king's bedchambers)
    m=r.m;s0=float((r.S(0,.02,.02/r.B)-r.S(0,b,b/r.B))[1]/(b-.02));L=r.A-r.H+.02;n=int(round(2*L/r.p));xs=-L+(np.arange(n+1))*2*L/n;z=np.linspace(-b,b,9);y=-s0*b+s0/(2*b)*(b*b-z*z)+.03;dy=-s0*z/b;q=np.sqrt(1+dy*dy);ny,nz=1/q,-dy/q
    def cov(k):
        a=np.linspace(PI,0,7);G=np.stack([np.stack([np.full(9,math.cos(t)*.082),y+math.sin(t)*.082*ny,z+math.sin(t)*.082*nz],1) for t in a]);N=np.stack([np.stack([np.full(9,math.cos(t)),math.sin(t)*ny,math.sin(t)*nz],1) for t in a]);U=np.stack([np.tile(np.linspace(0,.22,7)[:,None],(1,9)),np.tile(z[None],(7,1))],-1);k.grid(G,U,(CLAY,'#ffffff'),N=N,flip=True)
    def und(k):
        a=np.linspace(-.17,.17,5);G=np.stack([np.stack([np.full(9,t),y+(t/.17)**2*.05*ny,z+(t/.17)**2*.05*nz],1) for t in a]);U=np.stack([np.tile(a[:,None],(1,9)),np.tile(z[None],(5,1))],-1);k.grid(G,U,(CLAY,'#e8e8e8'),N=np.tile(np.stack([0*z,ny,nz],1)[None],(5,1,1)),flip=True)
    top=lambda x:r.S(x,np.zeros(len(x)),0)
    if m.lod:
        P=np.stack([top(xs)+np.array([0,a,c]) for a,c in zip(y+.05,z)],1);m.grid(P,np.stack([P[...,0],P[...,2]],-1)/SC[CLAY],(CLAY,'#d8d8d8'),flip=False)
    else:
        for f,o in((cov,xs),(und,(xs[1:]+xs[:-1])/2)):m.scatter(proto(f,'gok_%s_%d_%d'%(f.__name__,round(s0*1000),round(b*1000))),np.tile(np.eye(3),(len(o),1,1)),top(o),tint=.10)
    for sx in(1,-1): # the gable ridges pass over the crest
        x=sx*(r.A-r.H+.10);P=np.stack([np.full(9,x),r.S(x,0,0)[1]+y,z],1);r.rail(P+np.array([0,.27,0]),.28,.34,(LIME,'#f1ecdf'));r.rail(P+np.array([0,.30,0]),.34,.03,(CLAY,'#d8d8d8'))
        if not m.lod:r.capline(P,.30)
def cor_(r):return min(r.H*.95,3.4) if r.H<r.B-.01 else 3.2
def raft(r,zin,rad,mat,step=.335,dy=-.225,off=.62): # round rafters down to the outer purlin; fans at the corners. zin: depth inward from the eave where they start
    m=r.m;A,B=r.A,r.B;n=9 if not m.lod else 4;cor=cor_(r);END=(PAINT,'#c9b27c')
    def one(a,b):
        t=np.array([0,1.])[:,None];q=np.asarray(a)*(1-t)+np.asarray(b)*t;x,z=q[:,0],q[:,1];d=np.maximum(np.abs(z)/B,(np.abs(x)-(A-B))/B);P=r.S(x,z,d);P[:,1]+=[dy,dy-.05];m.tube(P,[rad*.93,rad],mat,n=n,cap=False,seg=1.3);e=P[0];v=P[0]-P[1];v/=np.linalg.norm(v);F=frame(-v);th=np.linspace(0,2*PI,11)[:-1];rr=rad*.93;p=np.r_[[e],e+rr*(np.cos(th)[:,None]*F[:,0]+np.sin(th)[:,None]*F[:,1])];i=np.arange(10)+1;j=i%10+1;u0,v0,u1,v1=AR['raft'];U=np.r_[[[.5,.5]],np.c_[.5+.46*np.cos(th),.5+.46*np.sin(th)]]*[u1-u0,v1-v0]+[u0,v0];m.add(p,np.tile(v,(11,1)),U,np.c_[0*i,j,i],(HART,'#ffffff'))
    for sg in(1,-1):
        L=A-cor;k=max(1,int(2*L/step));[one((x,(B-off)*sg),(x,(B-zin)*sg)) for x in np.linspace(-L,L,k+1)];L2=B-cor;k=max(1,int(2*L2/step)) if L2>.1 else 0;[one(((A-off)*sg,z),((A-zin)*sg,z)) for z in(np.linspace(-L2,L2,k+1) if k else [])]
        for sz in(1,-1):
            c=np.array((sg*(A-max(cor,zin)-.2),sz*(B-max(cor,zin)-.2)));k=int(round((cor-.1)/step*1.05))
            for i in range(1,k):
                e=cor*i/k
                for pa in(np.array((sg*(A-cor+e),sz*(B-off))),np.array((sg*(A-off),sz*(B-cor+e)))):one(pa,c+(pa-c)*.20)
def fly(r,step=.335):
    m=r.m;u0,v0,u1,v1=AR['buyeon'];A,B=r.A,r.B;cor=cor_(r)
    def one(a,b):
        t=np.array([0,1.])[:,None];q=np.asarray(a)*(1-t)+np.asarray(b)*t;x,z=q[:,0],q[:,1];d=np.maximum(np.abs(z)/r.B,(np.abs(x)-(r.A-r.B))/r.B);P=r.S(x,z,d);P[:,1]+=[-.105,-.12];m.beam(P[1],P[0],.085,.10,(PAINT,GRN),bv=0,seg=2);v=P[0]-P[1];v/=np.linalg.norm(v);F=frame(v);c=P[0]+v*.002;h=.04;s=F[:,0]*h;w=F[:,1]*h*1.15;m.add([c-s-w,c+s-w,c+s+w,c-s+w],np.tile(v,(4,1)),[[u0,v1],[u1,v1],[u1,v0],[u0,v0]],[[0,1,2],[0,2,3]],(HART,'#ffffff'))
    for sg in(1,-1):
        L=A-cor;k=int(2*L/step);[one((x,(B-.12)*sg),(x,(B-1.25)*sg)) for x in np.linspace(-L,L,k+1)];L2=B-cor;k=max(1,int(2*L2/step)) if L2>.1 else 0;[one(((A-.12)*sg,z),((A-1.25)*sg,z)) for z in(np.linspace(-L2,L2,k+1) if k else [])]
        for sz in(1,-1):
            c=np.array((sg*(A-cor-.2),sz*(B-cor-.2)));k=int(round((cor-.1)/step*1.05))
            for i in range(1,k):
                e=cor*i/k
                for pa in(np.array((sg*(A-cor+e),sz*(B-.12))),np.array((sg*(A-.12),sz*(B-cor+e)))):one(pa,pa+(c-pa)/np.linalg.norm(c-pa)*1.1)
def jap(q): # small seated clay figure for the hip ridges
    q.lathe([(.075,0),(.078,.05),(.062,.12),(.035,.165)],(CLAY,'#b9b4aa'),9);q.lathe([(0,.0),(.030,.015),(.036,.045),(.026,.075),(0,.085)][::-1],(CLAY,'#c6c1b6'),9,0,.155,.012);q.lathe([(0,.045),(.022,.04),(.028,.012),(.062,.004),(.064,-.004)],(CLAY,'#a8a398'),9,0,.232,.01)
    for s in(-1,1):q.tube([[s*.05,.13,.0],[s*.085,.075,.045],[s*.045,.035,.075]],[.018,.017,.015],(CLAY,'#b9b4aa'),5)
def hips(r,t0,w=.26,hh=.24,figs=5): # white-plastered hip ridges from t0 (distance in from the eave) down, with a row of figures
    m=r.m;J=[];JT=[]
    for sx in(1,-1):
        for sz in(1,-1):
            t=np.linspace(t0,.45,14);x=r.A-t;z=r.B-t;P=r.S(sx*x,sz*z,z/r.B);r.rail(P+np.array([0,hh,0]),w,hh+.14,(LIME,'#f1ecdf'));r.rail(P+np.array([0,hh+.03,0]),w+.06,.03,(CLAY,'#d8d8d8'))
            if not m.lod:r.capline(P[::-1],hh+.03)
            d=P[-1]-P[-2];r.mangwa(P[-1]+np.array([0,.03,0]),d,.42,.32);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[::-1],axis=0),axis=1))]
            if figs and not m.lod:
                for i in range(figs):
                    q=.35+i*.34;p=np.array([np.interp(q,L,P[::-1][:,c]) for c in range(3)]);J.append(p+[0,hh+.11,0]);JT.append(rotm(math.atan2(d[0],d[2]))*1.35)
            m.beam(r.S(sx*(r.A-.30),sz*(r.B-.30),1)+[0,-.22,0],r.S(sx*(r.A-min(t0,2.8)),sz*(r.B-min(t0,2.8)),(r.B-min(t0,2.8))/r.B)+[0,-.26,0],.20,.24,(PAINT,GRN),bv=.01 if not m.lod else 0)
    if J:m.scatter(proto(jap),np.array(JT),np.array(J),tint=.1)
def descend(r,w=.28,hh=.30): # ridges coming down beside the gables, and the gable faces
    m=r.m
    for sx in(1,-1):
        for sz in(1,-1):
            xg=r.A-r.H+.10;zg=r.B-r.H;z=np.linspace(.12,zg+.25,8);P=r.S(np.full(8,sx*xg),sz*z,z/r.B);r.rail(P+np.array([0,hh,0]),w,hh+.1,(LIME,'#f1ecdf'));r.rail(P+np.array([0,hh+.03,0]),w+.06,.03,(CLAY,'#d8d8d8'))
            if not m.lod:r.capline(P[::-1],hh+.03)
            r.mangwa(P[-1]+np.array([0,.05,0]),P[-1]-P[-2],.50,.36)
    gables(r,m)
def chwidu(m,p,sg,s=1.): # large end ornament of the main ridge
    m.push(*p,a=0 if sg>0 else PI,R=(rotm(0 if sg>0 else PI)*s));o=smoothpoly([(-.42,-.40),(.30,-.40),(.34,.05),(.42,.45),(.36,.80),(.12,1.02),(-.16,.96),(-.20,.80),(-.02,.78),(.06,.62),(-.06,.44),(-.30,.34),(-.46,.18)],2);m.poly(o,.26,(CLAY,'#bdbdbd'),.02);m.poly(o*[.72,.72]+[0,.02],.32,(CLAY,'#d2d2d2'),.02);m.pop()
def blue(m): # glazed tiles: the same shapes in a blue glaze
    out={}
    for f in(cover,under):
        nm,(p,n,u,c,t)=proto(f);c=c.copy();c[:,:3]=lin('#ffffff')*c[:,:3]*np.array([.050,.150,.230]);c[:,3]=GLAZE;out[f.__name__]=(nm+'_b',(p,n,u,c,t))
    return out['cover'],out['under']
def roof(m,w,d,out,yax,ov=1.6,hr=None,slope=.64,cut=None,lift=.55,cin=.32,glaze=False,figs=5,zin=None,big=1.,p=.33,nr=False): # tiles, eaves, rafters, ridges over an outer purlin whose axis is at yax
    B=d/2+out+ov;A=w/2+out+ov;R=B*slope;q=(d/2+out)/B;y=yax+.14+.36-R*((1-q)-.345*q*(1-q));r=PRoof(m,2*A,2*B,y,R,hr=B if hr is None else hr,lift=lift,out=cin,pal=True,p=p);r.cut=cut;full=r.H>=B-.01
    if glaze:r.CV,r.UN=blue(m)
    if m.lod:
        k=len(m.c);r.lay1()
        if glaze:
            for c in m.c[k:]:c[:,:3]=c[:,:3]*np.array([.050,.150,.230]);c[:,3]=GLAZE
    else:r.lay();r.eave();raft(r,zin or min(ov+out+1.2,(cut or 99)-.1),.075,(PAINT,GRN));fly(r)
    r.deck(-.135,(PAINT,'#357a64'));r.ledge(.50,.10,.07,(PAINT,RED),-.125,seg=.6);r.ledge(.10,.10,.06,(PAINT,RED),-.045,seg=.6);r.ledge(.08,.05,.05,(CLAY,'#9a9a9a'),.0,seg=.6)
    hips(r,cut if cut else(B*.985 if full else r.H),figs=figs)
    if cut: # flashing ridge against the upper wall
        n=20
        for a,b,ax in((A-cut,B-cut,0),(B-cut,A-cut,1)):
            for sg in(1,-1):
                u=np.linspace(-a,a,n);X,Z=(u,np.full(n,sg*b)) if ax==0 else(np.full(n,sg*b),u);P=r.S(X,Z,1-cut/B);r.rail(P+np.array([0,.26,0]),.30,.34,(LIME,'#f1ecdf'));r.rail(P+np.array([0,.29,0]),.36,.03,(CLAY,'#d8d8d8'))
                if not m.lod:r.capline(P,.29)
        return r
    if nr:nomaru(r);descend(r);return r
    P,h=ridge(r,max(.4,A-r.H+(.18 if not full else -.05)),plaster=.52*big,w=.30)
    for i,sg in((0,-1),(-1,1)):chwidu(m,P[i]+np.array([-sg*.05,.36*big,0]),sg,.95*big)
    if not full:descend(r)
    return r
# ---- stone terraces
def tier(m,x0,x1,z0,z1,h,y0,rg,skip='',cap=.20): # one terrace step: dressed coping on two courses
    c=(cap,(h-cap)*.5,(h-cap)*.5) if h>.55 else(cap,h-cap);cx,cz=(x0+x1)/2,(z0+z1)/2
    for nm,r,hx,hz in(('f',0,(x1-x0)/2,(z1-z0)/2),('b',PI,(x1-x0)/2,(z1-z0)/2),('r',PI/2,(z1-z0)/2,(x1-x0)/2),('l',-PI/2,(z1-z0)/2,(x1-x0)/2)):
        if nm in skip:continue
        m.push(cx,0,cz,r);y=y0+h
        if m.lod:m.box(-hx-.03,y0-.6,hz-.4,hx+.03,y,hz+.03,(GRAN,GR),0,3,ax=0)
        else:
            for i,q in enumerate(c):o=.04 if i==0 else 0;st2(m,-hx-o,hx+o,y-q,y,hz+o,rg,big=i==0);y-=q
            st2(m,-hx-.02,hx+.02,y0-.6,y0,hz+.02,rg)
        m.pop()
    m.floor(x0-.03,z0-.03,x1+.03,z1+.03,y0+h)
def st2(m,x0,x1,y0,y1,z,rg,big=False,gap=.006,dep=.45): # like stones(), with fewer points
    x=x0;lo,hi=(1.1,1.9) if big else(.7,1.35)
    while x<x1-.01:
        e=x+rg.uniform(lo,hi);e=x1 if x1-e<lo*.6 else e;k=rg.uniform(.86,1.06);c=lin(GR)*k*np.array([1,rg.uniform(.97,1.01),rg.uniform(.93,1.02)]);m.box(x+gap/2,y0+gap/2,z-dep,e-gap/2,y1-gap/2+rg.normal(0,.0015),z+rg.normal(0,.004),(GRAN,c),.014,.7,ax=0,skip='z-y-' if big else 'z-');x=e
def slabs(m,x0,z0,x1,z1,y,rg,sz=1.0,col=GR,holes=(),th=.05): # flat paving of dressed slabs; holes: rectangles left out
    if m.lod:m.box(x0,y-th,z0,x1,y,z1,(GRAN,col),0,4,skip='y-');return
    nz=max(1,int(round((z1-z0)/sz)));zz=np.linspace(z0,z1,nz+1);P=[];N=[];U=[];C=[];T_=[];k=0
    for a,b in zip(zz[:-1],zz[1:]):
        x=x0-rg.uniform(0,.6)
        while x<x1-.01:
            e=x+rg.uniform(.9,1.7)*sz;xa,xb=max(x,x0),min(e,x1);x=e
            if xb-xa<.05:continue
            if any(xa<h[2]-.02 and xb>h[0]+.02 and a<h[3]-.02 and b>h[1]+.02 for h in holes):
                # cut the slab at the hole's sides
                pcs=[(xa,xb)]
                for h in holes:
                    if a<h[3]-.02 and b>h[1]+.02:pcs=[q for p,r in pcs for q in((p,min(r,h[0])),(max(p,h[2]),r)) if q[1]-q[0]>.03]
            else:pcs=[(xa,xb)]
            for p,r in pcs:
                g=.004;w=.012;yy=y+rg.normal(0,.0025);t=[(p+g+w,yy,a+g+w),(r-g-w,yy,a+g+w),(r-g-w,yy,b-g-w),(p+g+w,yy,b-g-w),(p+g,yy-w,a+g),(r-g,yy-w,a+g),(r-g,yy-w,b-g),(p+g,yy-w,b-g)];nn=[(0,1,0)]*4+[(-.5,.7,-.5),(.5,.7,-.5),(.5,.7,.5),(-.5,.7,.5)];o=rg.random(2);P+=t;N+=nn;U+=[(q[0]/1.5+o[0],q[2]/1.5+o[1]) for q in t];q_=rg.uniform(.84,1.08);C+=[(*(lin(col)*q_*np.array([1,rg.uniform(.97,1.01),rg.uniform(.93,1.02)])),GRAN)]*8;T_+=[[k,k+2,k+1],[k,k+3,k+2]]+[z for i in range(4) for z in([k+i,k+(i+1)%4,k+i+4],[k+(i+1)%4,k+(i+1)%4+4,k+i+4])];k+=8
    if not P:return
    C=np.array(C);j=m.jit;m.jit=0;m.add(P,N,U,T_,(GRAN,'#ffffff'),tint=C[:,:3],raw=True);m.jit=j
    m.quad([x0,y-.03,z1],[x1,y-.03,z1],[x1,y-.03,z0],[x0,y-.03,z0],(EARTH,'#8a7a66'),seg=3)
def stairs(m,w,h,y0,rg,n=None,run=.33,royal=False,cheek=True): # steps against a terrace edge at z=0, coming out toward +z
    n=n or max(2,int(round(h/.19)));r=h/n;cw=1.5 if royal else 0
    for i in range(n-1):
        y=y0+h-(i+1)*r;z=(i+1)*run
        for a,b in(((-w/2,-cw/2),(cw/2,w/2)) if royal else((-w/2,w/2),)):
            if m.lod:m.box(a,y0-.3,z-run-.05,b,y,z,(GRAN,GR),0,3)
            else:st2(m,a,b,y-r-(.3 if i==n-2 else 0),y,z,rg,big=True,dep=run+.1)
        m.floor(-w/2,-.1,w/2,z,y)
    L=(n-1)*run
    if royal: # sloping slab with two phoenixes
        a=np.array([0,y0+h+.01,-.02]);b=np.array([0,y0+.05,L+.02]);x=np.array([cw/2,0,0]);art(m,b-x,b+x,a+x,a-x,'dap',seg=.5)
        for sg in(1,-1):m.push(sg*(cw/2-.02),0,0,-PI/2);m.poly([(-.05,y0-.3),(L+.12,y0-.3),(L+.12,y0+.10),(0,y0+h+.03),(-.05,y0+h+.03)],.14,(GRAN,GR),.01);m.pop()
        m.quad([-cw/2,y0-.3,L+.02],[cw/2,y0-.3,L+.02],[cw/2,y0+.05,L+.02],[-cw/2,y0+.05,L+.02],(GRAN,GR))
    if cheek:
        for sg in(1,-1):m.push(sg*(w/2+.13),0,0,-PI/2);m.poly([(-.05,y0-.3),(L+.18,y0-.3),(L+.18,y0+.14),(L+.02,y0+.20),(.10,y0+h+.03),(-.05,y0+h+.03)],.26,(GRAN,GR),.014);m.pop();m.solid(sg*(w/2+.13)-.13,-.05,sg*(w/2+.13)+.13,L+.16,y0-1,y0+h)
def coffers(m,x0,z0,x1,z1,y,s=.62,hole=None): # panelled ceiling seen from below
    nx=max(1,int(round((x1-x0)/s)));nz=max(1,int(round((z1-z0)/s)));X=np.linspace(x0,x1,nx+1);Z=np.linspace(z0,z1,nz+1)
    if m.lod:m.quad([x0,y,z0],[x1,y,z0],[x1,y,z1],[x0,y,z1],(PAINT,'#2a5a4a'),seg=4);return
    inh=lambda a,b:hole and hole[0]-.01<a<hole[2]+.01 and hole[1]-.01<b<hole[3]+.01
    for a,b in zip(X[:-1],X[1:]):
        for c,d in zip(Z[:-1],Z[1:]):
            if inh((a+b)/2,(c+d)/2):continue
            art(m,[a+.05,y,c+.05],[b-.05,y,c+.05],[b-.05,y,d-.05],[a+.05,y,d-.05],'ceil',seg=1)
    for a in X:m.box(a-.045,y-.10,z0,a+.045,y+.01,z1,(PAINT,GRN),.006,1.2,ax=2,skip='y+')
    for c in Z:m.box(x0,y-.10,c-.045,x1,y+.01,c+.045,(PAINT,GRN),.006,1.2,ax=0,skip='y+')
def boss(m,x,z,y,w): # raised centre of the ceiling with the pair of phoenixes
    h=.55;a=w/2
    for r in range(4):m.push(x,0,z,r*PI/2);strip(m,-a,a,y,y+h,-a,'gild',w/2,1);m.box(-a,y-.12,-a-.06,a,y+.04,-a+.06,(PAINT,RED),.01,1,ax=0);m.pop()
    m.push(x,0,z);art(m,[-a,y+h,-a],[a,y+h,-a],[a,y+h,a],[-a,y+h,a],'phx',seg=.7);m.pop()
def beamx(m,a,b,y,z,h=.45,t=.34,key='beam'): # painted cross beam along x at depth z
    m.push(0,0,z);artbox(m,a,y,-t/2,b,y+h,t/2,key);m.pop()
def beamz(m,a,b,y,x,h=.45,t=.34,key='beam'):
    m.push(x,0,(a+b)/2,PI/2);l=(b-a)/2;artbox(m,-l,y,-t/2,l,y+h,t/2,key);m.pop()
def candle(m,x,z,y,h=1.15): # brass candlestand; the flame is a lamp
    m.push(x,y,z);m.lathe([(0,h),(.012,h),(.05,h-.01),(.052,h-.03),(.016,h-.05),(.014,h*.55),(.030,h*.5),(.014,h*.45),(.014,.10),(.05,.07),(.13,.03),(.14,0)],(BRONZE,'#e8c070'),14);m.lathe([(0,.17),(.018,.165),(.021,0)],(CLOTH,'#efe4c8'),8,0,h,0);m.lathe([(0,.055),(.006,.03),(.009,.012),(0,0)],(GLOW,'#ffc070'),6,0,h+.172,0);m.pop();A,o=m.st[-1];m.lamps.append([*(A@np.array([x,y+h+.22,z])+o),7.])
def throne(m,z,y,w=4.4,d=3.0,h=1.05,top=4.4): # dais, throne, folding frame, screen, canopy. centre of the dais at (0,z)
    m.push(0,y,z);R_=(PAINT,'#8c2418');G_=(BRONZE,'#e2b45a');X,Z=w/2,d/2
    m.box(-X-.12,0,-Z-.12,X+.12,.14,Z+.12,R_,.02,.5);m.box(-X,.14,-Z,X,h-.12,Z,R_,.01,.5);m.box(-X-.10,h-.12,-Z-.10,X+.10,h,Z+.10,R_,.02,.5)
    for r,L,o in((0,X,Z),(PI/2,Z,X),(-PI/2,Z,X)):m.push(0,0,0,r);strip(m,-L+.05,L-.05,.20,h-.18,o+.004,'gild',1.9);m.pop()
    m.floor(-X-.1,-Z-.1,X+.1,Z+.1,h)
    if m.lod:m.pop();return
    ms=(MAT,'#e6d8a8');m.box(-X+.15,h,-Z+.15,X-.15,h+.015,Z-.15,ms,.004,.6)
    def steps(sw,n=5):
        r=h/n
        for i in range(n-1):m.box(-sw/2,0,i*.26,sw/2,h-(i+1)*r,(i+1)*.26,R_,.012,.5,ax=0);m.floor(-sw/2,i*.26-.02,sw/2,(i+1)*.26,h-(i+1)*r)
        for s in(-1,1):m.push(s*(sw/2+.05),0,0,-PI/2);m.poly([(0,0),(1.12,0),(1.12,.12),(.04,h+.05),(0,h+.05)],.09,R_,.01);m.pop()
    m.push(0,0,Z+.10);steps(1.5);m.pop();[(m.push(s*(X+.10),0,.15,s*PI/2),steps(.95),m.pop()) for s in(-1,1)]
    # railing with lotus posts
    def rail(a,b):
        a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);n=max(1,int(round(L/.7)))
        for i in range(n+1):p=a+(b-a)*i/n;m.lathe([(0,.62),(.02,.60),(.045,.55),(.03,.50),(.048,.47),(.035,.44),(.035,.0)],R_,10,p[0],h,p[1])
        for yy in(.16,.42):m.beam([a[0],h+yy,a[1]],[b[0],h+yy,b[1]],.045,.05,R_,bv=.006)
        for i in range(n):
            p,q=a+(b-a)*(i+.12)/n,a+(b-a)*(i+.88)/n;u0,v0,u1,v1=AR['gild'];k=.27
            for f in((p,q),(q,p)):m.quad([f[0][0],h+.19,f[0][1]],[f[1][0],h+.19,f[1][1]],[f[1][0],h+.40,f[1][1]],[f[0][0],h+.40,f[0][1]],(HART,'#ffffff'),uv=(u0,v1,u0+(u1-u0)*k,v0),seg=1)
    e=.0;rail((-X+.06,Z-.04),(-.86,Z-.04));rail((.86,Z-.04),(X-.06,Z-.04))
    for s in(-1,1):rail((s*(X-.05),Z-.04),(s*(X-.05),.72));rail((s*(X-.05),-.42),(s*(X-.05),-Z+.1))
    # screen of the sun, moon and five peaks in a red frame
    sw,sh=min(w-.5,4.0),2.45;zs=-Z+.42;m.push(0,h,zs);m.sign('obong',sw,sh) if 0 else None
    A=json.load(open(ROOT+'/jongno/data/art.json'))['obong'];k=4;e=1.5;fw=sw/k
    for i in range(k): # four folding leaves, slightly angled
        a=.10*(1 if i%2 else -1);m.push((i+.5-k/2)*fw,.12+sh/2,0,a);u0=(A[0]+e+(A[2]-2*e)*i/k)/AW;u1=(A[0]+e+(A[2]-2*e)*(i+1)/k)/AW;m.quad([-fw/2+.03,-sh/2+.03,.024],[fw/2-.03,-sh/2+.03,.024],[fw/2-.03,sh/2-.03,.024],[-fw/2+.03,sh/2-.03,.024],(ART,'#ffffff'),uv=(u0,(A[1]+A[3]-e)/AW,u1,(A[1]+e)/AW),seg=.5);m.box(-fw/2,-sh/2-.06,-.022,fw/2,sh/2+.02,.020,R_,.008,.6)
        for c in((-fw/2,-sh/2,-fw/2+.04,sh/2),(fw/2-.04,-sh/2,fw/2,sh/2),(-fw/2,-sh/2,fw/2,-sh/2+.04),(-fw/2,sh/2-.04,fw/2,sh/2)):m.box(c[0],c[1],.018,c[2],c[3],.036,G_,.004,1)
        m.pop()
    m.pop()
    # the throne: red lacquer and gilt, with a three-leaf openwork back
    m.push(0,h,-Z+1.25);sx,sz,sy=.52,.36,.50
    m.box(-sx-.10,.0,-sz-.08,sx+.10,.07,sz+.12,R_,.015);m.box(-sx,.07,-sz,sx,sy-.06,sz,R_,.012);strip(m,-sx+.02,sx-.02,.10,sy-.08,sz+.003,'gild',1.0);[(m.push(0,0,0,s*PI/2),strip(m,-sz+.02,sz-.02,.10,sy-.08,sx+.003,'gild',.7),m.pop()) for s in(-1,1)]
    m.box(-sx-.05,sy-.06,-sz-.04,sx+.05,sy,sz+.05,R_,.015);m.box(-sx+.06,sy,-sz+.08,sx-.06,sy+.07,sz-.03,(CLOTH,'#a02c30'),.03,.2);m.box(-sx+.02,.0,sz+.16,sx-.02,.13,sz+.44,R_,.012)
    o=smoothpoly([(-.5,0),(.5,0),(.52,.42),(.40,.66),(.22,.74),(.12,.92),(0,.98),(-.12,.92),(-.22,.74),(-.40,.66),(-.52,.42)],2);m.push(0,sy,-sz-.02);m.poly(o,.06,G_,.012);m.poly(o*[.78,.76]+[0,.07],.075,R_,.008);m.pop();[(m.push(0,sy+.36,-sz+.025),art(m,[-.26,-.26,0],[.26,-.26,0],[.26,.26,0],[-.26,.26,0],'phx'),m.pop())]
    for s in(-1,1):
        m.tube([[s*sx,sy+.42,-sz],[s*(sx+.02),sy+.40,-.05],[s*(sx+.03),sy+.30,sz*.7],[s*(sx+.04),sy+.36,sz+.05]],[.035,.038,.036,.05],G_,10,seg=.06);m.lathe([(0,.07),(.045,.05),(.06,0),(.045,-.045),(0,-.06)],G_,10,s*(sx+.04),sy+.38,sz+.07)
        for q in(-.2,.12):m.tube([[s*sx,sy,q],[s*(sx+.02),sy+.36,q]],.022,G_,8)
        m.push(s*.86,.02,-.30,-s*.62);o2=smoothpoly([(-.32,0),(.32,0),(.33,.8),(.24,1.12),(0,1.30),(-.24,1.12),(-.33,.8)],2);m.poly(o2,.05,G_,.01);m.poly(o2*[.80,.86]+[0,.06],.064,R_,.006);art(m,[-.22,.30,.034],[.22,.30,.034],[.22,.74,.034],[-.22,.74,.034],'phx');m.pop()
    m.push(0,.02,-.56);o3=smoothpoly([(-.55,0),(.55,0),(.56,.95),(.40,1.32),(.16,1.42),(0,1.58),(-.16,1.42),(-.40,1.32),(-.56,.95)],2);m.poly(o3,.05,G_,.01);m.poly(o3*[.86,.88]+[0,.06],.064,R_,.006);m.pop();m.pop()
    # canopy on four posts
    zc=-Z+1.25;cw,cd=1.75,1.15;T=top-h
    for sx_ in(-1,1):
        for sz_ in(-1,1):m.tube([[sx_*cw,h,zc+sz_*cd],[sx_*cw,h+T,zc+sz_*cd]],.055,R_,12,seg=.8);m.lathe([(.055,.16),(.09,.10),(.10,0)],G_,12,sx_*cw,h,zc+sz_*cd)
    m.push(0,h+T,zc)
    for r,L,o in((0,cw,cd),(PI,cw,cd),(PI/2,cd,cw),(-PI/2,cd,cw)):
        m.push(0,0,0,r);m.box(-L-.1,-.04,o-.09,L+.1,.10,o+.09,R_,.012,.6,ax=0);strip(m,-L,L,-.30,-.04,o+.02,'gild',.95);strip(m,-L,L,-.30,-.04,o+.015,'gild',.95,-1);strip(m,-L-.1,L+.1,.10,.52,o+.10,'dfar',2.4);m.quad([-L-.1,.10,o+.09],[L+.1,.10,o+.09],[L+.32,.62,o+.32],[-L-.32,.62,o+.32],(HART,'#ffffff'),uv=(AR['dfar'][0],AR['dfar'][3],AR['dfar'][2],AR['dfar'][1]),seg=.8);m.box(-L-.36,.62,o+.22,L+.36,.70,o+.36,G_,.01,.8,ax=0);strip(m,-L-.36,L+.36,.70,.92,o+.33,'gild',1.0);m.pop()
        n=int(L*2/.24)
        m.push(0,0,0,r);[m.lathe([(0,0),(.022,-.05),(.026,-.09),(.012,-.17),(0,-.18)],G_,8,-L+(i+.5)*2*L/n,-.30,o+.018) for i in range(n)];m.pop()
    art(m,[-cw,.08,-cd],[cw,.08,-cd],[cw,.08,cd],[-cw,.08,cd],'phx',seg=.6);m.box(-cw-.30,.92,-cd-.30,cw+.30,.98,cd+.30,R_,.01,1);m.pop()
    for s in(-1,1):m.solid(s*.9-.55,-Z+.7-.1,s*.9+.55,-Z+1.7,0,h+2) if 0 else None
    m.solid(-.75,-Z+.55,.75,-Z+1.7,h-.2,h+1.4);m.pop()
