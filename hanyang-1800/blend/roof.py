# Tiled roofs laid tile by tile: under-tiles, cover tiles, ridges, eave ends, rafters, soffit.
from lib import *
def arc(r,a0,a1,n):a=np.linspace(a0,a1,n);return np.c_[np.cos(a)*r,np.sin(a)*r]
def cover(m): # cover tile: length 1 along +z (up the slope), lower end at z=0, crown toward +y
    lo=arc(.078,PI,0,7);hi=arc(.070,PI,0,7);G=np.stack([np.c_[lo,np.zeros(7)],np.c_[hi,np.ones(7)]],1);N=np.stack([np.c_[lo/.078,np.zeros(7)]]*2,1);U=np.stack([np.stack([np.linspace(0,.22,7)]*2,1),np.tile([0,.3],(7,1))],-1);m.grid(G,U,(CLAY,'#ffffff'),N=N,flip=True)
    i=arc(.052,PI,0,7);G=np.stack([np.c_[i,np.zeros(7)],np.c_[lo,np.zeros(7)]],1);m.grid(G,U*.3,(CLAY,'#c8c8c8'),N=np.tile([0,0,-1.],(7,2,1)),flip=False)
def under(m): # under tile: shallow trough
    x=np.linspace(-.155,.155,5);y=(x/.155)**2*.05;n=np.c_[-2*x/.155**2*.05,np.ones(5),np.zeros(5)];n/=np.linalg.norm(n,axis=1,keepdims=True);G=np.stack([np.c_[x,y,np.zeros(5)],np.c_[x*.94,y,np.ones(5)]],1);U=np.stack([np.stack([x]*2,1),np.tile([0,.3],(5,1))],-1);m.grid(G,U,(CLAY,'#e8e8e8'),N=np.stack([n,n],1),flip=True)
    G=np.stack([np.c_[x,y-.02,np.zeros(5)],np.c_[x,y,np.zeros(5)]],1);m.grid(G,U*.2,(CLAY,'#b8b8b8'),N=np.tile([0,0,-1.],(5,2,1)))
class Roof:
    def __init__(s,m,W,D,y,R,hr=0,lift=.32,out=.18,pal=False,k=.345,ridge_up=.16,p=.30):
        s.m=m;s.A=W/2;s.B=D/2;s.y=y;s.R=R;s.H=hr;s.lift=lift;s.out=out;s.pal=pal;s.k=k;s.ru=ridge_up;s.p=p
        s.CV,s.UN=proto(cover),proto(under)
    def prof(s,q):return s.R*((1-q)-s.k*q*(1-q))
    def S(s,x,z,q): # surface point for plan position (x,z), q = 0 ridge .. 1 eave
        x=np.asarray(x,float);z=np.asarray(z,float);ax=np.minimum(1,np.abs(x)/s.A);az=np.minimum(1,np.abs(z)/s.B);e=s.out*ax**4*az**4;return np.stack(np.broadcast_arrays(x+np.sign(x)*e,s.y+s.prof(q)+s.lift*ax**3.4*az**3+s.sag(x)*(1-az),z+np.sign(z)*e),-1)
    def sag(s,x):return s.ru*np.abs(x/s.A)**2.4
    def paths(s): # plan lines for tile rows: (list of 3D paths from eave to top, spacing side dir)
        o=[];n=int(round(2*s.A/s.p));xs=-s.A+(np.arange(n+1))*2*s.A/n
        for sg in(1,-1):o.append((xs,lambda x,sg=sg:s.row(x,sg,0)))
        if s.H:
            n=int(round(2*s.B/s.p));zs=-s.B+(np.arange(n+1))*2*s.B/n
            for sg in(1,-1):o.append((zs,lambda z,sg=sg:s.row(z,sg,1)))
        return o
    def row(s,c,sg,side,n=26):
        if not side:
            t=s.A-abs(c);top=0 if not s.H or t>=s.H else s.B-t
            if s.B-top<.12:return None
            z=np.linspace(s.B,max(top,.04),n)*sg;return s.S(np.full(n,c),z,np.abs(z)/s.B)
        t=s.B-abs(c);top=min(s.H,t)
        if top<.12:return None
        d=np.linspace(0,top,n);return s.S((s.A-d)*sg,np.full(n,c),(s.B-d)/s.B)
    def lay(s): # place all tiles
        m=s.m;rg=m.rg
        for cs,f in s.paths():
            step=cs[1]-cs[0]
            for kind in(0,1):
                T=[];O=[];ex=.315 if kind==0 else .165
                for i,c in enumerate(cs if kind==0 else cs[:-1]+step/2):
                    P=f(c)
                    if P is None:continue
                    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=max(1,int(round(L[-1]/ex)));e=L[-1]/n;a=np.arange(n)*e-(.02 if kind==0 else -.0);Q=lambda q:np.stack([np.interp(q,L,P[:,j]) for j in range(3)],-1)
                    p0,p1=Q(np.maximum(a,0)),Q(np.minimum(a+e,L[-1]));p0[0]-=(p1[0]-p0[0])/e*(.05 if kind==0 else .03);d=p1-p0;l=np.linalg.norm(d,axis=1,keepdims=True);d/=l
                    g=(Q(min(.3,L[-1]))-Q(0));h=np.array([g[0],0,g[2]]);h/=np.linalg.norm(h);sd=np.cross([0,1,0],h);j=rg.normal(0,.014 if kind==0 else .008,(n,1));d=d+sd*j;d/=np.linalg.norm(d,axis=1,keepdims=True);x=np.cross([0,1,0],d);x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(d,x);tl=rg.normal(.045 if kind==0 else .10,.010,(n,1));d2=d-y*tl;d2/=np.linalg.norm(d2,axis=1,keepdims=True);y2=np.cross(d2,x)
                    w=1.0 if kind==0 else step/.30;le=(l+.03)
                    M=np.stack([x*w,y2,d2*le],2);T.append(M);O.append(p0+y*((.050 if kind==0 else .012)+tl*0)+sd*rg.normal(0,.004,(n,1))+y*rg.normal(0,.003,(n,1)))
                m.scatter(s.CV if kind==0 else s.UN,np.concatenate(T),np.concatenate(O),tint=.17)
    def lay1(s): # distant version: continuous corrugation
        m=s.m
        for cs,f in s.paths():
            st=cs[1]-cs[0]
            for c in cs:
                P=f(c)
                if P is None:continue
                P=P[::5] if len(P)>10 else P;P=np.r_[P[:-1],[f(c)[-1]]];h=P[1]-P[0];h[1]=0;h/=np.linalg.norm(h);sd=np.cross([0,1,0],h);w=st/2;pr=[(-w,.02),(-.075,.03),(-.05,.11),(.05,.11),(.075,.03),(w,.02)]
                G=np.stack([P+sd*a+np.array([0,b,0]) for a,b in pr]);U=np.stack([np.tile(np.arange(6)[:,None]*.06+m.rg.random(),(1,len(P))),np.tile(np.linspace(0,3,len(P)),(6,1))],-1);m.grid(G,U,(CLAY,'#f0f0f0'),flip=True)
    def eave(s): # plugs and lips at the lower edge
        m=s.m;disc=proto((lambda q:(q.lathe([(0,.012),(.030,.012),(.034,.020),(.050,.020),(.055,.010),(.070,.010),(.074,.018),(.084,.018),(.086,.0),(.086,-.05)],(CLAY,'#dcdcdc'),14)) if s.pal else q.lathe([(0,.02),(.05,.012),(.066,-.006),(.070,-.04)],(LIME,'#a39a8a'),12)),'disc_p' if s.pal else 'disc_g')
        for cs,f in s.paths():
            T=[];O=[]
            for c in cs:
                P=f(c)
                if P is None:continue
                d=P[1]-P[0];d/=np.linalg.norm(d);x=np.cross([0,1,0],d);x/=np.linalg.norm(x);y=np.cross(d,x);T.append(np.stack([x,-d,y],1)@np.eye(3));O.append(P[0]-d*.075+y*.052)
            T=np.array(T);
            if s.pal or 1:m.scatter(disc,T,np.array(O),tint=.08)
            if s.pal:
                T=[];O=[];a=np.linspace(-1,1,7)
                def lip(q):
                    x=a*.14;y=a*a*.05;G=np.stack([np.c_[x,y-.10+.035*a*a,0*x],np.c_[x,y,0*x]],1);q.grid(G,np.stack([np.stack([x]*2,1),np.tile([0,.1],(7,1))],-1),(CLAY,'#d8d8d8'),N=np.tile([0,0,-1.],(7,2,1)));q.grid(np.stack([np.c_[x*.75,y*.8-.075+.02*a*a,0*x-.012],np.c_[x*.75,y*.8-.02,0*x-.012]],1),np.zeros((7,2,2)),(CLAY,'#f0f0f0'),N=np.tile([0,0,-1.],(7,2,1)))
                L=proto(lip);st=cs[1]-cs[0]
                for c in cs[:-1]+st/2:
                    P=f(c)
                    if P is None:continue
                    d=P[1]-P[0];d/=np.linalg.norm(d);x=np.cross([0,1,0],d);x/=np.linalg.norm(x);y=np.cross(d,x);r=rotm(0,.30,0);T.append(np.stack([x*st/.3,y,d],1));O.append(P[0]-d*.04+y*.012)
                m.scatter(L,np.array(T),np.array(O),tint=.08)
    def ledge(s,off,w,h,mat,dy=0,inset=0,seg=.45): # timber that follows the eave curve
        m=s.m;E=[]
        n=max(4,int(2*s.A/seg));x=np.linspace(-1,1,n+1)
        for sg in(1,-1):E.append(s.S(x*(s.A-off),np.full(n+1,(s.B-off)*sg),1-off/s.B))
        if s.H:
            n=max(4,int(2*s.B/seg));z=np.linspace(-1,1,n+1)
            for sg in(1,-1):E.append(s.S(np.full(n+1,(s.A-off)*sg),z*(s.B-off),1-off/s.B))
        for P in E:s.rail(P+np.array([0,dy,0]),w,h,mat)
    def rail(s,P,w,h,mat): # rectangular section swept along P, top at P
        m=s.m;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);sd=np.cross([0,1,0],T);sd/=np.linalg.norm(sd,axis=1,keepdims=True);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]/SC[mat[0]];o=m.rg.random(2);up=np.array([0,1.,0]);C=[P+sd*w/2,P-sd*w/2,P-sd*w/2-up*h,P+sd*w/2-up*h]
        for i in range(4):
            a,b=C[i],C[(i+1)%4];ww=(w if i%2==0 else h)/SC[mat[0]];G=np.stack([a,b]);U=np.stack([np.stack([np.full(len(P),o[0]+i*.2),L+o[1]],-1),np.stack([np.full(len(P),o[0]+i*.2+ww),L+o[1]],-1)]);nn=[up*0+up,-sd,-up,sd][i];N=np.broadcast_to(nn if nn.ndim>1 else nn[None],P.shape);m.grid(G,U,mat,N=np.stack([N,N]),flip=False) if _ok(G,N) else m._gridf(G,U,mat,np.stack([N,N]))
        for k,sg in((0,-1),(-1,1)):
            q=np.array([c[k] for c in C]);t=[[0,1,2],[0,2,3]];f=np.cross(q[1]-q[0],q[2]-q[0])@T[k]*sg;m.add(q,np.tile(T[k]*sg,(4,1)),np.array([[0,0],[w,0],[w,h],[0,h]])/SC[mat[0]]+o,t if f>0 else [x[::-1] for x in t],mat)
    def deck(s,dy,mat,dn=True,nz=9): # continuous sheet under the tiles (seen between rafters)
        m=s.m;q0=.02
        for sg in(1,-1):
            nx=max(8,int(2*s.A/.5));u=np.linspace(-1,1,nx+1);v=np.linspace(q0,1,nz);X=np.empty((nx+1,nz));Z=np.empty_like(X)
            for j,q in enumerate(v):
                t=s.B*(1-q);xe=s.A-t if s.H and t<s.H else(s.A if not s.H else s.A-s.H);X[:,j]=u*xe;Z[:,j]=q*s.B*sg
            P=s.S(X,Z,np.abs(Z)/s.B);P[...,1]+=dy;U=np.stack([X,Z],-1)/SC[mat[0]];m.grid(P,U,mat,flip=(sg<0)==dn)
        if s.H:
            for sg in(1,-1):
                nx=max(6,int(2*s.B/.5));u=np.linspace(-1,1,nx+1);v=np.linspace(0,s.H,5);X=np.empty((nx+1,5));Z=np.empty_like(X)
                for j,t in enumerate(v):Z[:,j]=u*(s.B-t);X[:,j]=(s.A-t)*sg
                P=s.S(X,Z,1-np.tile(v,(nx+1,1))/s.B);P[...,1]+=dy;m.grid(P,np.stack([Z,X],-1)/SC[mat[0]],mat,flip=(sg>0)==dn)
    def course(s,P,n,w,mat,th=.026,l=.30,gap=.004): # n layers of flat tiles along path P (their base)
        m=s.m;L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];Q=lambda q:np.stack([np.interp(q,L,P[:,j]) for j in range(3)],-1)
        for i in range(n):
            k=max(1,int(L[-1]/(l if not m.lod else 1.5)));q=(np.arange(k+1)-(i%2)*.5+.0)/k*L[-1];q=np.clip(np.r_[q,L[-1]],0,L[-1])
            for a,b in zip(q[:-1],q[1:]):
                if b-a<.03:continue
                A,B=Q(a),Q(b);j=m.rg.normal(0,.004);wi=w+(.02 if i%2 else 0)+m.rg.normal(0,.003);up=np.array([0,(i+.5)*(th+gap)+j*.3,0]);m.beam(A+up,B+up,wi,th,mat,bv=.004,seg=1)
    def capline(s,P,y,big=1.): # cover tiles along a ridge
        m=s.m;L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=max(1,int(L[-1]/.3));q=np.linspace(0,L[-1],n+1);Q=np.stack([np.interp(q,L,P[:,j]) for j in range(3)],-1)+np.array([0,y,0]);d=Q[1:]-Q[:-1];l=np.linalg.norm(d,axis=1,keepdims=True);d/=l;x=np.cross([0,1,0],d);x/=np.linalg.norm(x,axis=1,keepdims=True);up=np.cross(d,x);r=m.rg.normal(.03,.01,(n,1));d2=d-up*r;m.scatter(s.CV,np.stack([x*1.15*big,np.cross(d2,x)*1.15*big,d2*(l+.03)],2),Q[:-1],tint=.12)
        if s.pal is not None:
            for e,sg in((Q[0],-1),(Q[-1],1)):pass
    def mangwa(s,p,d,h=.34,w=.30): # upright end tile
        m=s.m;d=np.array([d[0],0,d[2]],float);d/=np.linalg.norm(d);x=np.cross([0,1,0],d);m.push(*p,R=np.stack([x,[0,1,0],d],1)@rotm(0,-.22));a=np.linspace(0,PI,11);o=np.r_[[[-w/2,-.05],[w/2,-.05]],np.c_[np.cos(a)*w/2,h-w/2+np.sin(a)*w/2]];m.poly(o,.035,(CLAY,'#d0d0d0'),.006);o2=o*[.72,.72]+[0,.045];m.push(0,0,.022);m.poly(o2,.02,(CLAY,'#f4f4f4'),.008);m.pop();m.push(0,h*.45,.03);m.lathe([(0,.03),(.03,.026),(.05,.01),(.055,0)],(CLAY,'#ffffff'),12) if 0 else None;m.pop();m.pop()
def _ok(G,N):
    f=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0]);return f@N[0]>0
def ridge(s,xr,n=6,w=.24,plaster=None,ends=1): # main ridge at the top
    m=s.m;k=25;x=np.linspace(-xr,xr,k);P=s.S(x,np.zeros(k),0);P[:,1]+=.03
    if plaster:
        h=plaster;s.rail(P+np.array([0,h,0]),w,h+.1,(LIME,'#f4f0e6'));s.rail(P+np.array([0,h+.035,0]),w+.07,.035,(CLAY,'#d8d8d8'));s.rail(P+np.array([0,.05,0]),w+.07,.04,(CLAY,'#d8d8d8'));s.capline(P,h+.035)
        return P,h
    s.course(P,n,w,(CLAY,'#dedede'));h=n*.03;s.capline(P,h)
    if ends:
        for i,sg in((0,-1),(-1,1)):s.mangwa(P[i]+np.array([sg*.02,h*.35,0]),(sg,0,0))
    return P,h
def rafters(s,zin,r,mat,endmat=None,step=.34,dy=-.17,off=.22,inner=None,fly=None,n=9): # round rafters square to the eaves, fanning at hipped corners. zin: plan distance from centre where they start
    m=s.m;A,B=s.A,s.B
    def one(a,b,ra,fan=0): # a eave point (x,z) b inner point, both in plan; follow the surface
        k=2 if m.lod else 5;t=np.linspace(0,1,k)[:,None];q=np.asarray(a)*(1-t)+np.asarray(b)*t;x,z=q[:,0],q[:,1];d=np.maximum(np.abs(z)/B,(np.abs(x)-(A-B))/B if s.H else 0);P=s.S(x,z,d);P[:,1]+=dy;
        if fan or ins>1:P=P[0]*(1-t)+P[-1]*t
        m.tube(P,[ra*.93,ra],mat,n=5 if m.lod else n,cap=False)
        e=P[0];v=P[0]-P[1];v/=np.linalg.norm(v);F=frame(-v);th=np.linspace(0,2*PI,13)[:-1];rr=ra*.93;q=np.r_[[e],e+rr*(np.cos(th)[:,None]*F[:,0]+np.sin(th)[:,None]*F[:,1])];i=np.arange(12)+1;j=i%12+1;em=endmat or mat;m.add(q,np.tile(v,(13,1)),np.r_[[[.5,.5]],np.c_[.5+.5*np.cos(th),.5+.5*np.sin(th)]]*.12+m.rg.random(2),np.c_[0*i,j,i],em)
    ins=inner if inner is not None else 0.
    xs=np.arange(-A+(.25 if not s.H else 0),A+1e-6,step)
    cor=s.H and max(s.H*.95,B-zin+.5)
    for sg in(1,-1):
        L=A-(cor if s.H else .2);k=int(2*L/step)
        for x in np.linspace(-L,L,k+1):one((x,(B-off)*sg),(x,ins*sg),r)
        if s.H:
            L2=B-cor
            k=max(1,int(2*L2/step)) if L2>.1 else 0
            for z in(np.linspace(-L2,L2,k+1) if k else []):one(((A-off)*sg,z),((A-B+max(.4,zin-.6))*sg,z),r)
            for sz in(1,-1):
                c=(sg*(A-cor-.2),sz*(B-cor-.2));k=int(round((cor-.1)/step*1.05))
                for i in range(1,k):
                    e=(cor)*i/k;pa=(sg*(A-cor+e),sz*(B-off));pb=(sg*(A-off),sz*(B-cor+e))
                    one(pa,(c[0]*1+.0+(pa[0]-c[0])*.18,c[1]+(pa[1]-c[1])*.18),r,1);one(pb,(c[0]+(pb[0]-c[0])*.18,c[1]+(pb[1]-c[1])*.18),r,1)
