import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
from lib import *;from roof import *;from brackets import *;import json
AR=json.load(open(ROOT+'/blend/art.json'));RED='#a83c28';REDD='#93301f';GRN='#3f8a72'
def artbox(m,x0,y0,z0,x1,y1,z1,key,back=True,dark=GRN): # beam whose two long vertical faces carry a painted strip (long side = x)
    u0,v0,u1,v1=AR[key];m.box(x0,y0,z0,x1,y1,z1,(PAINT,dark),.012,.5,ax=0,skip='z+ z-' if back else 'z+');e=.012
    for sg in((1,-1) if back else (1,)):
        z=z1 if sg>0 else z0;a,b=(x0,x1) if sg>0 else(x1,x0);m.quad([a,y0+e,z],[b,y0+e,z],[b,y1-e,z],[a,y1-e,z],(HART,'#ffffff'),uv=(u0,v1,u1,v0),seg=.4)
def stones(m,x0,x1,y0,y1,z,rg,gap=.006,dep=.45,lmin=.8,lmax=1.5,col='#f2ece2',face=.0): # one course of dressed stone along x, front face at z
    x=x0
    while x<x1-.01:
        l=rg.uniform(lmin,lmax);e=x+l
        if x1-e<lmin*.6:e=x1
        d=rg.normal(0,.006);sh=rg.uniform(.86,1.06);c=lin(col)*sh*np.array([1,rg.uniform(.97,1.01),rg.uniform(.93,1.02)]);m.box(x+gap/2,y0+gap/2,z-dep,e-gap/2,y1-gap/2+rg.normal(0,.002),z+d+face,(GRAN,c),.016,.22,ax=0);x=e
def platform(m,X,Z,h,courses,rg,below=.7):
    n=len(courses)
    for r,(hx,hz) in((0,(X,Z)),(PI,(X,Z)),(PI/2,(Z,X)),(-PI/2,(Z,X))):
        m.push(0,0,0,r);y=h
        for i,c in enumerate(courses):
            y0=y-c;o=(.03 if i==0 else -.0-.012*0);inset=0 if r in(0,PI) else .0;stones(m,-hx-o,hx+o,y0,y,hz+o,rg,lmin=.9 if i==0 else .6,lmax=1.7 if i==0 else 1.25,dep=.5 if i==0 else .4);y=y0
        stones(m,-hx-.02,hx+.02,-below,y,hz+.02,rg);m.pop()
def paving(m,x0,z0,x1,z1,y,s=.33,col='#d9d4c8',mat=None):
    def tile(q):
        g=.004;h=.5-g;c=h-.012;P=[(-c,0,-c),(c,0,-c),(c,0,c),(-c,0,c),(-h,-.012,-h),(h,-.012,-h),(h,-.012,h),(-h,-.012,h)];n=[(0,1,0)]*4+[(-.5,.7,-.5),(.5,.7,-.5),(.5,.7,.5),(-.5,.7,.5)];q.add(P,n,np.array([[p[0],p[2]] for p in P])*.3,[[0,2,1],[0,3,2]]+[t for i in range(4) for t in([i,(i+1)%4,i+4],[(i+1)%4,(i+1)%4+4,i+4])],mat or(CLAY,col))
    nx=int(round((x1-x0)/s));nz=int(round((z1-z0)/s));sx=(x1-x0)/nx;sz=(z1-z0)/nz;i,j=np.meshgrid(np.arange(nx),np.arange(nz),indexing='ij');o=np.stack([x0+(i.ravel()+.5)*sx,y+m.rg.normal(0,.0025,nx*nz),z0+(j.ravel()+.5)*sz],-1);T=np.tile(np.diag([sx,1,sz]),(nx*nz,1,1)).astype(float);T[:,1,0]=m.rg.normal(0,.006,nx*nz);T[:,1,2]=m.rg.normal(0,.006,nx*nz)
    m.scatter(proto(tile,'pave%s%s'%((mat or(0,))[0],col)),T,o,tint=.16)
def column(m,x,z,y0,y1,r,mat=(PAINT,RED),base=True,head=None):
    if base:m.lathe([(0,y0+.16),(r*1.32,y0+.16),(r*1.42,y0+.13),(r*1.5,y0+.06),(r*1.62,y0+.0),(r*1.62,y0-.1)],(GRAN,'#e8e2d6'),20,x,0,z)
    yb=y0+(.15 if base else 0);k=9;t=np.linspace(0,1,k);rr=r*(1+.05*np.sin(PI*np.minimum(1,t*1.25+.05)))*(1-.09*t);m.tube(np.c_[np.full(k,x),yb+(y1-yb)*t,np.full(k,z)],rr,mat,n=22 if not m.lod else 8,cap=False)
    if head:
        u0,v0,u1,v1=AR['head'];th=np.linspace(0,2*PI,23);hh=.42;q=r*.935
        G=np.stack([np.c_[x+q*np.sin(th),np.full(23,y1-hh),z+q*np.cos(th)],np.c_[x+q*np.sin(th),np.full(23,y1),z+q*np.cos(th)]],1);N=np.stack([np.c_[np.sin(th),0*th,np.cos(th)]]*2,1);uu=(th/PI)%1.0001;U=np.stack([np.stack([u0+(u1-u0)*(th/2/PI)]*2,1),np.tile([v1,v0],(23,1))],-1);m.grid(G,U,(HART,'#ffffff'),N=N)
def bay(n,w,k=1.18):
    s=np.array([k if n%2 and i==(n-1)//2 and n>2 else 1 for i in range(n)],float);return np.r_[-w/2,-w/2+np.cumsum(s/s.sum())*w]
def artpoly(m,pts,th,key,edge=(PAINT,REDD),b=.008): # flat carved board with a painted face each side
    m.poly(pts,th,edge,b);q=np.asarray(pts,float);lo,hi=q.min(0),q.max(0);t=earcut(q);u0,v0,u1,v1=AR[key];U=np.c_[u0+(u1-u0)*(q[:,0]-lo[0])/(hi[0]-lo[0]),v1+(v0-v1)*(q[:,1]-lo[1])/(hi[1]-lo[1])];c=q.mean(0);i=c+(q-c)*.985
    for sg in(1,-1):m.add(np.c_[i,np.full(len(q),sg*(th/2+.0015))],np.tile([0,0,sg],(len(q),1)),U,t if sg>0 else t[:,::-1],(HART,'#ffffff'))
def build(lod=0,seed=11):
    m=Mesh(seed,lod);rg=m.rg;w,d=9.,7.;b=.9;X=bay(3,w);Z=bay(2,d,1.1);yc=4.35
    platform(m,5.85,4.85,b,[.17,.36,.37],rg);paving(m,-5.4,-4.4,5.4,4.4,b+.004,.36 if not lod else 1.2)
    m.floor(-5.88,-4.88,5.88,4.88,b)
    for i in range(3): # front steps with cheek stones
        z0=4.88+(2-i)*.0;y=b-(i+1)*b/4;stones(m,-1.35,1.35,-.4,y,4.9+(i+1)*.33,rg,dep=.36,lmin=1.1,lmax=1.5);m.floor(-1.35,4.8,1.35,4.9+(i+1)*.33,y)
    for q in(-1,1):m.push(q*1.5,0,4.88);m.push(0,0,0,-PI/2);m.poly([(0,-.4),(1.12,-.4),(1.12,.16),(.98,.22),(.12,b+.03),(0,b+.03)],.24,(GRAN,'#efe9de'),.014);m.pop();m.pop();m.solid(q*1.5-.13,4.8,q*1.5+.13,6.0,-.5,b)
    cols=[(x,z) for x in X for z in(Z[0],Z[-1])]+[(x,Z[1]) for x in(X[0],X[-1])]
    for x,z in cols:column(m,x,z,b,yc,.19,head=1)
    # sill, screens of square bars, rails
    r_=lambda a,c,z,rot:None
    sides=[(0,X,d/2,'F'),(PI,X,d/2,'B'),(PI/2,Z,w/2,'R'),(-PI/2,Z,w/2,'L')]
    for a,E,off,nm in sides:
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            p,q=E[i]+.17,E[i+1]-.17;door=nm=='F' and i==1
            m.box(p-.05,b+.02,off-.10,q+.05,b+.25,off+.10,(PAINT,REDD),.012,.4,ax=0);m.box(p-.05,yc-.62,off-.075,q+.05,yc-.44,off+.075,(PAINT,REDD),.012,.4,ax=0)
            artbox(m,p-.02,yc-.33,off-.10,q+.02,yc,off+.10,'beam' if q-p>2.6 else 'beam2')
            y0,y1=b+.25,yc-.62
            if door:
                for s in(-1,0,1):
                    if s:m.box((p if s<0 else q-.13),y0,off-.08,(p+.13 if s<0 else q),y1,off+.08,(PAINT,REDD),.01,.4)
                mid=(p+q)/2
                for s in(-1,1):
                    a0,a1=(p+.14,mid-.006) if s<0 else(mid+.006,q-.14)
                    for xx in(a0,a1-.09):m.box(xx,y0+.02,off-.045,xx+.09,y1-.02,off+.045,(PAINT,RED),.008,.4)
                    for yy,hh in((y0+.02,.16),(y0+.95,.12),(y1-.16,.14)):m.box(a0+.09,yy,off-.04,a1-.09,yy+hh,off+.04,(PAINT,RED),.008,.4,ax=0)
                    m.box(a0+.09,y0+.18,off-.014,a1-.09,y0+.95,off+.014,(PAINT,RED),.004,.3,ax=1);n=6
                    for k in range(n):xx=a0+.09+(k+.5)/n*(a1-a0-.18);m.box(xx-.022,y0+1.07,off-.022,xx+.022,y1-.16,off+.022,(PAINT,RED),.006,.45)
                m.tube([[mid-.22,y0+1.01,off+.075],[mid+.22,y0+1.01,off+.075]],.022,(BRONZE,'#b8b0a8'),8)
                for s in(-1,1):m.tube([[mid+s*.12,y0+1.01,off+.04],[mid+s*.12,y0+1.01,off+.10]],.012,(BRONZE,'#b8b0a8'),6)
            else:
                n=int(round((q-p)/.155))
                for k in range(n):xx=p+(k+.5)/n*(q-p);j=rg.normal(0,.004);m.box(xx-.030+j,y0,off-.030,xx+.030+j,y1,off+.030,(PAINT,RED),.007,.45)
                for yy in(b+1.25,b+2.15):m.box(p-.02,yy,off-.045,q+.02,yy+.085,off+.045,(PAINT,REDD),.008,.4,ax=0)
            m.solid(E[i],off-.12,E[i+1],off+.12,b-1,yc)
            mid=(p+q)/2;m.push(mid,yc+.02,off);artpoly(m,HWA*[.95,1.],.10,'hwaban');m.pop()
            # purlin + support, painted
            m.box(E[i],yc+.42,off-.065,E[i+1],yc+.58,off+.065,(PAINT,GRN),.01,.5,ax=0)
        m.tube([[E[0]-.62,yc+.72,off],[E[-1]+.62,yc+.72,off]],.155,(PAINT,GRN),16,seg=.5)
        for x in E[1:-1] if nm in'RL' else E: # capital block and two carved arms, inside and out
            m.box(x-.17,yc+.0,off-.17,x+.17,yc+.09,off+.17,(PAINT,GRN),.01);m.box(x-.21,yc+.09,off-.21,x+.21,yc+.18,off+.21,(PAINT,RED),.012)
            m.push(x,yc-.30,off,-PI/2);artpoly(m,WING,.11,'wing');m.push(0,.47,0);artpoly(m,WING2,.10,'wing2');m.pop();m.pop()
            m.box(x-.09,yc+.18,off-.48,x+.09,yc+.42,off+.05,(PAINT,GRN),.01)
        m.pop()
    for x in X[1:-1]: # crossbeams, posts, ceiling timbers
        artb=lambda y0,y1,l:(m.push(x,0,0,PI/2),artbox(m,-l,y0,-.16,l,y1,.16,'beam'),m.pop());artb(yc+.42,yc+.86,d/2-.1);artb(yc+1.75,yc+2.05,1.7)
        for z in(-1.45,1.45):m.box(x-.11,yc+.86,z-.11,x+.11,yc+1.75,z+.11,(PAINT,GRN),.012)
        m.box(x-.12,yc+2.05,-.12,x+.12,yc+2.75,.12,(PAINT,GRN),.012)
    for z in(-1.45,1.45):m.tube([[-3.35,yc+2.02,z],[3.35,yc+2.02,z]],.14,(PAINT,GRN),12,seg=.6)
    m.tube([[-3.3,yc+2.95,0],[3.3,yc+2.95,0]],.15,(PAINT,GRN),12,seg=.6)
    m.box(-2.2,yc+.55,-.24,2.2,yc+1.0,.24,(BEAM,'#c0a890'),.03,.3,ax=0) # bell beam
    # the bell
    B=b+.42;H=2.72;pr=[(.90,0),(1.045,0),(1.05,.02),(1.045,.10),(1.02,.115),(1.02,.115),(1.012,.40),(1.012,.40),(1.04,.41),(1.04,.44),(1.006,.45),(1.006,.45),(.985,1.05),(.985,1.05),(1.02,1.06),(1.028,1.09),(1.015,1.12),(1.028,1.15),(1.015,1.18),(.972,1.19),(.972,1.19),(.935,1.72),(.935,1.72),(.96,1.73),(.955,1.77),(.90,1.80),(.90,1.80),(.86,1.96),(.78,2.12),(.62,2.27),(.42,2.36),(.20,2.39),(0,2.40)]
    m.lathe(pr,(BRONZE,'#ffffff'),64,0,B,0);m.lathe([(.90,0),(.90,.3),(.86,1.7),(.6,2.15),(0,2.2)][::-1],(BRONZE,'#b0b0b0'),40,0,B,0)
    t=np.linspace(0,PI,15);m.tube(np.c_[np.cos(t)*.34,B+2.36+np.sin(t)*.46,0*t],.085+.02*np.sin(t*9),(BRONZE,'#e0e0e0'),12) # dragon loop
    for q in(-1,1):m.push(q*.42,B+2.42,0,0 if q>0 else PI);m.lathe([(0,-.06),(.10,-.02),(.12,.05),(.09,.13),(0,.16)],(BRONZE,'#e0e0e0'),14);m.tube([[.05,.05,0],[.2,.02,0]],[.07,.04],(BRONZE,'#e0e0e0'),8);[m.tube([[0,.12,s*.05],[-.06,.22,s*.08],[-.14,.25,s*.09]],[.018,.012,.004],(BRONZE,'#e0e0e0'),6) for s in(-1,1)];m.pop()
    m.tube([[-.2,yc+.5,0],[-.2,B+2.85,0],[.0,B+2.72,0],[.2,B+2.85,0],[.2,yc+.5,0]],.03,(BRONZE,'#8a8a8a'),8)
    m.solid(-1.05,-1.05,1.05,1.05,b,b+3)
    # striker log on ropes
    m.tube([[1.18,2.25,0],[1.6,2.25,0],[3.7,2.27,0]],[.135,.15,.14],(BEAM,'#cbb79c'),16,seg=.3);[m.tube([[x,2.40,0],[x+.02,yc+.62,0]],.016,(MAT,'#c8b080'),6) for x in(1.9,3.2)];[m.tube(np.c_[np.full(13,x),2.255+np.sin(np.linspace(0,2*PI,13))*.165,np.cos(np.linspace(0,2*PI,13))*.165],.016,(MAT,'#c8b080'),6,cap=False) for x in(1.88,1.93,3.18,3.23)]
    for x in(1.9,3.2):m.beam([x,yc+.62,-1.4],[x,yc+.62,1.4],.12,.14,(PAINT,GRN))
    # roof
    ys=yc+.72+.155+.40;Bz=d/2+1.8;R=Bz*.66;q=(d/2)/Bz;y=ys-R*((1-q)-.345*q*(1-q));r=Roof(m,w+3.6,d+3.6,y,R,hr=2.75,lift=.55,out=.32,pal=True)
    (r.lay1 if lod else r.lay)();
    if not lod:r.eave()
    rafters(r,d/2,.075,(PAINT,GRN),endmat=None,step=.335,dy=-.225,off=.62,inner=1.45) if not lod else None
    if not lod:flying(r,m)
    r.deck(-.135,(PAINT,'#357a64'));r.ledge(.50,.10,.07,(PAINT,RED),-.125);r.ledge(.10,.10,.06,(PAINT,RED),-.045);r.ledge(.08,.05,.05,(CLAY,'#9a9a9a'),.0)
    P,h=ridge(r,r.A-r.H+.18,plaster=.42,w=.26)
    for i,sg in((0,-1),(-1,1)): # ridge-end ornaments
        m.push(*(P[i]+np.array([-sg*.10,.30,0])),a=0 if sg>0 else PI);m.poly(smoothpoly([(-.30,-.35),(.26,-.35),(.30,.10),(.34,.40),(.24,.62),(.02,.72),(-.18,.62),(-.12,.52),(.02,.52),(.06,.40),(-.10,.30),(-.26,.12)],2),.24,(CLAY,'#c4c4c4'),.02);m.pop()
    desc(r,m,.26,.30);gables(r,m)
    sg=json.load(open(ROOT+'/jongno/data/art.json'))['s:鍾閣'];hh=.52;ww=hh*sg[2]/sg[3];m.push(0,yc+.16,d/2+.62,0,.20);m.box(-ww/2-.09,-hh/2-.09,-.08,ww/2+.09,hh/2+.09,-.012,(PAINT,'#5a2418'),.012);
    m.sign('s:鍾閣',ww,hh);[m.box(*e,(PAINT,RED),.01) for e in((-ww/2-.10,hh/2,-.04,ww/2+.10,hh/2+.08,.03),(-ww/2-.10,-hh/2-.08,-.04,ww/2+.10,-hh/2,.03),(-ww/2-.10,-hh/2,-.04,-ww/2,hh/2,.03),(ww/2,-hh/2,-.04,ww/2+.10,hh/2,.03))];m.pop()
    return m
def flying(r,m,step=.335): # second tier of square rafters
    u0,v0,u1,v1=AR['buyeon']
    def one(a,b):
        t=np.array([0,1.])[:,None];q=np.asarray(a)*(1-t)+np.asarray(b)*t;x,z=q[:,0],q[:,1];d=np.maximum(np.abs(z)/r.B,(np.abs(x)-(r.A-r.B))/r.B);P=r.S(x,z,d);P[:,1]+=[-.105,-.12];m.beam(P[1],P[0],.085,.10,(PAINT,GRN),bv=.006,seg=1);v=P[0]-P[1];v/=np.linalg.norm(v);F=frame(v);c=P[0]+v*.002;h=.04;s=F[:,0]*h;w=F[:,1]*h*1.15;m.add([c-s-w,c+s-w,c+s+w,c-s+w],np.tile(v,(4,1)),[[u0,v1],[u1,v1],[u1,v0],[u0,v0]],[[0,1,2],[0,2,3]],(HART,'#ffffff'))
    A,B=r.A,r.B;cor=r.H*.95;c0=None
    for sg in(1,-1):
        L=A-cor;k=int(2*L/step);[one((x,(B-.12)*sg),(x,(B-1.25)*sg)) for x in np.linspace(-L,L,k+1)];L2=B-cor;k=max(1,int(2*L2/step));[one(((A-.12)*sg,z),((A-1.25)*sg,z)) for z in np.linspace(-L2,L2,k+1)]
        for sz in(1,-1):
            c=np.array((sg*(A-cor-.2),sz*(B-cor-.2)));k=int(round((cor-.1)/step*1.05))
            for i in range(1,k):
                e=cor*i/k
                for pa in(np.array((sg*(A-cor+e),sz*(B-.12))),np.array((sg*(A-.12),sz*(B-cor+e)))):one(pa,pa+(c-pa)/np.linalg.norm(c-pa)*1.1)
def desc(r,m,w,hh): # descending ridges and hip ridges
    for sx in(1,-1):
        for sz in(1,-1):
            xg=r.A-r.H+.10;zg=r.B-r.H;z=np.linspace(.12,zg+.25,8);P=r.S(np.full(8,sx*xg),sz*z,z/r.B);r.rail(P+np.array([0,hh,0]),w,hh+.1,(LIME,'#f4f0e6'));r.rail(P+np.array([0,hh+.03,0]),w+.06,.03,(CLAY,'#d8d8d8'));r.capline(P[::-1],hh+.03);r.mangwa(P[-1]+np.array([0,.05,0]),P[-1]-P[-2],.46,.34)
            t=np.linspace(r.H+.0,.45,12);x=r.A-t;zz=r.B-t;P=r.S(sx*x,sz*zz,zz/r.B);h2=hh*.8;r.rail(P+np.array([0,h2,0]),w,h2+.12,(LIME,'#f4f0e6'));r.rail(P+np.array([0,h2+.03,0]),w+.06,.03,(CLAY,'#d8d8d8'));r.capline(P[::-1],h2+.03);r.mangwa(P[-1]+np.array([0,.03,0]),P[-1]-P[-2],.42,.32)
            m.beam(r.S(sx*(r.A-.30),sz*(r.B-.30),1)+[0,-.20,0],r.S(sx*(r.A-r.H),sz*(r.B-r.H),(r.B-r.H)/r.B)+[0,-.18,0],.20,.24,(PAINT,GRN),bv=.015)
def gables(r,m,mat=(PAINT,'#8c3a26')):
    zg=r.B-r.H;xg=r.A-r.H-.05
    for sx in(1,-1):
        z=np.linspace(-zg,zg,15);top=r.S(np.full(15,xg),z,np.abs(z)/r.B)[:,1]-.10;bot=np.full(15,r.y+r.prof(zg/r.B)-.1);n=len(z)
        for i in range(n-1):
            a,b=z[i],z[i+1];h=max(top[i],top[i+1],bot[0]+.02);m.push(sx*xg,0,0);m.box(-.03,bot[0],a+.004,.03,min(top[i],top[i+1])+.03,b-.004,mat,.004,.4,ax=1) if min(top[i],top[i+1])>bot[0]+.05 else None;m.pop()
        for sz in(1,-1): # barge boards
            q=np.linspace(0,zg+.15,9);P=r.S(np.full(9,sx*(xg+.17)),sz*q,q/r.B);r.rail(P+np.array([0,-.02,0]),.05,.34,(PAINT,RED))
