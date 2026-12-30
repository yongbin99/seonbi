# The city wall of Hanyang with the gates not yet rebuilt, Hongjimun with its water gate, and the beacons on Namsan, as in early summer 1800. build(kind, lod). Front of every model is +z; +z is outside the city.
# Wall lengths: 5 m along x, y=0 the wall walk, z=0 the middle line. The page bends them along the line of the wall, so courses must run on from one length to the next: their heights, waves and end offsets belong to the kind of masonry, not to the single length.
from dongdae import *
import dongdae as Dg,namdae as Nd,sajik as Sj
from nae import nangan
WL,WH=5.0,7.6;f0=lambda y:1.80-.066*y
MAS=dict( # heights from the top down, wave of the courses, widths as a multiple of the height, corner radius, bulge, scatter of the face, colours
 t=([.20,.24,.19,.26,.22,.28,.21,.25,.30,.22,.27,.31,.24,.29,.33,.26,.30,.35,.28,.33,.36,.30,.38,.40,.42],.030,(1.1,2.5),.30,.030,.030,['#a99f8d','#9b917f','#b4a792','#8f877a','#a8967c']),
 s=([.17,.18,.20,.21,.23,.25,.27,.29,.31,.34,.37,.40,.43,.47,.50,.54,.58,.62,.66,.70],.018,(1.25,2.3),.24,.040,.012,['#c2b6a2','#b5a994','#cbbfab','#aba08d','#bfae94']),
 j=([.42,.44,.43,.45,.44,.42,.45,.46,.44,.45,.46,.46,.47,.48,.48,.50,.50],.004,(.88,1.14),.07,.012,.007,['#c9bfae','#d2c8b6','#beb3a1','#c7b9a3','#d6cdbc']),
 m=([.42,.44,.43,.45,.44,.30,.33,.36,.39,.42,.45,.49,.53,.57,.61,.65,.68],.010,(1.0,1.9),.16,.026,.010,['#c0b5a2','#cabfac','#b3a893','#bbaa90','#ccc2b0']))
def lay(kind,seed): # corner points of every stone: list of (4x2 corners, row)
    H,amp,(lo,hi),_,_,_,_=MAS[kind];kr=np.random.default_rng(sum(map(ord,kind))*7);rg=np.random.default_rng(seed);H=np.array(H)*WH/sum(H);Y=np.r_[0,-np.cumsum(H)]+.06;ph=kr.uniform(0,6.283,(len(Y),3));am=kr.uniform(.3,1,(len(Y),3));off=kr.uniform(-.42,.42,len(H));S=[]
    def yk(k,x):
        if k==0:return Y[0]
        return Y[k]+amp*sum(am[k,n]*math.sin((n+1)*2*PI*x/WL+ph[k,n]) for n in range(3))
    for k,h in enumerate(H):
        lo_,hi_=(lo,hi) if kind!='m' or k>4 else (.9,1.16);x0=-WL/2+off[k];x1=x0+WL;n=max(2,int(round(WL/(h*(lo_+hi_)/2))));w=rg.uniform(lo_,hi_,n);X=np.r_[0,np.cumsum(w)]/w.sum()*WL+x0;t=rg.normal(0,.16 if kind=='t' else .05 if kind=='s' or kind=='m' and k>4 else .006,n+1)*h;t[0]=t[-1]=0
        for i in range(n):
            a,b=X[i],X[i+1];ta,tb=t[i],t[i+1];S.append((np.array([[a-ta,yk(k+1,a)],[b-tb,yk(k+1,b)],[b+tb,yk(k,b)],[a+ta,yk(k,a)]]),k))
    return S
def pil(q,r,ins): # rounded outline of a stone, 8 points
    P=[];q=np.asarray(q);c=q.mean(0);e=q-c;q=c+e*(1-ins/np.maximum(np.abs(e).max(0),.03))
    for i in range(4):
        a,b,d=q[i-1],q[i],q[(i+1)%4];l0,l1=np.linalg.norm(a-b),np.linalg.norm(d-b);R=r*min(l0,l1);P+=[b+(a-b)/l0*R,b+(d-b)/l1*R]
    return np.array(P),c
def skin(m,kind,seed):
    H,amp,_,r,bl,sc,cols=MAS[kind];rg=m.rg;S=lay(kind,seed);f=f0
    Yb=np.linspace(.03,.06-WH,8);back='#5b544a' if kind!='j' else '#6d655a'
    for a,b in zip(Yb[:-1],Yb[1:]):m.quad([-WL/2-.43,b,f(b)-.075],[WL/2-.0,b,f(b)-.075],[WL/2-.0,a,f(a)-.075],[-WL/2-.43,a,f(a)-.075],(GRAN,back),seg=9)
    P=[];N=[];U=[];C=[];T=[];k=0
    for q,row in S:
        c=lin(cols[int(rg.integers(len(cols)))])*rg.uniform(.80,1.10)*np.array([1,rg.uniform(.97,1.015),rg.uniform(.90,1.03)]);dz=rg.normal(0,sc);rr=r*rg.uniform(.75,1.2);s_=min(np.ptp(q[:,0]),np.ptp(q[:,1]));top=row==0
        if kind=='m' and row<5:rr=.07;b_=.012
        else:b_=bl*rg.uniform(.6,1.25)
        if m.lod:
            o,_=pil(q,.12,.010) if kind!='j' else (np.repeat(q+(q.mean(0)-q)*np.array([.03,.03]),2,0),0);o=o[::2] if kind=='j' else o;n=len(o);z=f(o[:,1])+dz+b_*.6;P.append(np.c_[o,z]);nn=np.zeros((n,3));nn[:,2]=1;nn[:,1]=.066;N.append(nn);U.append(o/1.6+rg.random(2));C.append(np.tile(c,(n,1)));T.append(np.array([[0,i,i+1] for i in range(1,n-1)])+k);k+=n;continue
        o,ce=pil(q,rr,.006);d=o-ce;l=np.linalg.norm(d,axis=1,keepdims=True);d=d/l;e=min(.05,s_*.20) if kind!='j' and not(kind=='m' and row<5) else .020;o2=o-d*np.minimum(e,l*.6)
        z=lambda p,h:f(p[:,1])+dz+h;R0=np.c_[o+d*.004,z(o,-.095)];R1=np.c_[o,z(o,-.012)];R2=np.c_[o2,z(o2,b_*.75)];n0=np.c_[d*.85,np.full(8,.5)];n1=np.c_[d*.62,np.full(8,.78)];n2=np.c_[d*.10,np.full(8,1.)];n2[:,1]+=.066
        P.append(np.r_[R0,R1,R2]);nn=np.r_[n0,n1,n2];N.append(nn/np.linalg.norm(nn,axis=1,keepdims=True));U.append(np.r_[o+d*.08,o,o2]/1.6+rg.random(2));C.append(np.r_[np.tile(c*.62,(8,1)),np.tile(c*.92,(8,1)),np.tile(c,(8,1))])
        i=np.arange(8);j=(i+1)%8;t=np.r_[np.c_[i,j,j+8],np.c_[i,j+8,i+8],np.c_[i+8,j+8,j+16],np.c_[i+8,j+16,i+16],[[16,16+a,17+a] for a in range(1,7)]];T.append(t+k);k+=24
    P,N,U,C,T=[np.concatenate(v) for v in(P,N,U,C,T)];f_=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);b=(f_*N[T].sum(1)).sum(1)<0;T[b]=T[b][:,::-1];m.add(P,N,U,T,(GRAN,'#ffffff'),tint=np.clip(C,0,8))
def wbody(kind,seed):
    def g(lod):
        m=Mesh(1600+seed,lod);rg=m.rg;skin(m,kind,seed);h=WL/2
        m.quad([-h,.06,1.80],[h,.06,1.80],[h,.06,.98],[-h,.06,.98],(GRAN,'#a39a8a'),seg=2.5) # ledge under the parapet
        # the walk: trodden earth, worn in the middle, with grass along the edges
        X=np.linspace(-h,h,13 if not lod else 3);Z=np.array([-1.95,-1.5,-1.1,-.6,-.1,.4,.8,1.03]) if not lod else np.array([-1.95,-.9,.2,1.03]);G=np.stack(np.meshgrid(X,Z,indexing='ij'),-1);x,z=G[...,0],G[...,1];per=np.sin(2*PI*x/WL+1)*.5+np.sin(4*PI*x/WL+z*3)*.5;w=np.clip(1-np.abs(z+.35)/.85,0,1);y=.045-.03*w+.012*per*(1-w)-np.where(z<-1.8,.34,0);k0=len(m.c)
        m.grid(np.stack([x,y,z],-1),np.stack([x,z],-1)/2.6,(EARTH2,'#ffffff'));q=np.array(m.c[k0]);W=w.reshape(-1)[:,None];q[:,:3]=lin('#a5a59b')*W+lin('#7f866b')*(1-W);m.c[k0]=q
        if not lod:
            for i in range(26): # tufts
                a=rg.uniform(-h,h);b=-1.85+abs(rg.normal(0,.28)) if rg.random()<.6 else 1.0-abs(rg.normal(0,.12));s=rg.uniform(.6,1.2)
                for j in range(5):
                    t=rg.uniform(0,6.283);d=np.array([math.cos(t),0,math.sin(t)]);v=np.array([-d[2],0,d[0]])*.010*s;o=np.array([a,.0,b])+rg.normal(0,.03,3)*[1,0,1];tp=o+d*rg.uniform(.05,.14)*s+[0,rg.uniform(.10,.26)*s,0];m.add([o-v,o+v,tp],[[d[0]*.3,.9,d[2]*.3]]*3,np.array([[0,0],[1,0],[.5,1]])*.1,[[0,1,2]],(CLOTH,['#7f8f48','#92984f','#6c8240','#a59f5e'][int(rg.integers(4))]))
        return m
    return g
def wpar(L,seed): # battlement, with a foot that is buried where the walk rises and shows where it falls
    def g(lod):
        m=Mesh(1640+seed,lod);rg=m.rg;m.push(0,.04,1.40);batt(m,L,rg);h=L/2-.07
        if lod:m.box(-h,-1.35,-.38,h,0,.38,(GRAN,'#aca291'),0,3)
        else:
            for s in(1,-1):
                m.push(0,0,0,0 if s>0 else PI)
                for j in range(4):crs(m,-h,h,-(j+1)*.33,-j*.33,.385,rg,None,.4,.85,.3,rg.choice([ST,OLD,'#c4b8a2']),.012)
                m.pop()
            [m.box(e-.03,-1.35,-.375,e+.03,0,.375,(GRAN,'#b3a998'),0,.6) for e in(-h+.02,h-.02)]
        m.pop();return m
    return g
def ins(key,w,h,seed): # a builders' mark cut into a face stone; y=0 its middle, z=0 the face of the wall
    def g(lod):
        m=Mesh(seed,lod);m.box(-w/2-.05,-h/2-.05,-.14,w/2+.05,h/2+.05,.050,(GRAN,'#c4b9a6'),.03,1.,skip='z-');art(m,[-w/2,-h/2,.0545],[w/2,-h/2,.0545],[w/2,h/2,.0545],[-w/2,h/2,.0545],key,seg=9);return m
    return g
# ---- gates with one arch and a pavilion of a single storey
GT=dict( # half width, half depth, height of the base; width and height of the arch; pavilion; roof; board
 dni=dict(W=10,D=5,H=5.8,A=(4.6,4.8),p=(12.5,6.0,3.4),hr=None,name='s:敦義門',nh=1.0,ov=1.65,n=1),
 sou=dict(W=8.25,D=4.5,H=5.2,A=(4.2,4.35),p=(10.5,5.4,3.1),hr=2.25,name='s:昭義門',nh=.86,ov=1.5,n=0),
 hyh=dict(W=9,D=4.7,H=5.4,A=(4.4,4.55),p=(11.5,5.6,3.2),hr=None,name='s:惠化門',nh=.92,ov=1.55,n=0,paint='phx'),
 gwh=dict(W=8.25,D=4.5,H=5.2,A=(4.2,4.35),p=(10.5,5.4,3.1),hr=None,name='s:光熙門',nh=.86,ov=1.5,n=0),
 chu=dict(W=7.75,D=4.3,H=5.0,A=(3.9,4.15),p=(10.0,5.2,3.0),hr=None,name='s:彰義門',nh=.86,ov=1.5,n=0,paint='phx'),
 sjg=dict(W=6,D=3.0,H=5.4,A=(3.2,3.8),p=None,name=None),
 hji=dict(W=7,D=3.75,H=5.0,A=(3.9,4.1),p=(9.38,4.02,2.9),hr=None,name='s:弘智門',nh=.86,ov=1.4,n=0,paint='phx'))
def spout(m,x,y,z): # stone spout below the parapet, shaped like a lotus leaf
    m.push(x,y,z,0,.30);t=np.linspace(-1.25,1.25,15);u=np.linspace(0,1,7);T_,U_=np.meshgrid(t,u,indexing='ij');r=.24*(.45+.55*U_)*(1+.10*np.cos(T_*7)*U_);G=np.stack([np.sin(T_)*r,-np.cos(T_)*r+.14,U_*.62],-1)
    m.grid(G,np.stack([T_*.2,U_*.5],-1),(GRAN,'#d2c8b7'),flip=False);m.grid(G+np.array([0,-.05,0])*1.,np.stack([T_*.2,U_*.5],-1),(GRAN,'#c4b9a6'),flip=True);m.box(-.2,-.24,-.3,.2,.16,.03,(GRAN,'#c9beac'),.03);m.pop()
def cock(m,x,y,z): # carved wooden cock hung under the eaves
    B=(PAINT,'#8a5a30');m.push(x,y,z,.5);m.tube([[0,.62,0],[0,.24,0]],.008,(BRONZE,'#50483f'),5)
    n=9;t=np.linspace(0,1,n);c=np.stack([np.zeros(n),.10-.05*np.sin(t*PI)+.20*np.maximum(0,t-.6)*1.6,-.30+.62*t],-1);m.tube(c,.012+.115*np.sin(np.clip(t*1.02,0,1)*PI)**.8,B,12)
    m.tube([[0,.20,.27],[0,.30,.34],[0,.36,.37]],[.05,.045,.03],B,8);m.poly([(-.05,0),(.05,0),(.04,.06),(.015,.03),(0,.07),(-.02,.03),(-.045,.05)],.015,(PAINT,'#a8322a'),0) if 0 else m.box(-.008,.37,.30,.008,.45,.41,(PAINT,'#a8322a'),.004);m.tube([[0,.35,.39],[0,.33,.46]],[.018,.002],(PAINT,'#c8a040'),6)
    for i in range(5):a=.35+i*.28;m.tube([[0,.14,-.26],[(i-2)*.01,.14+.24*math.sin(a),-.26-.22*math.cos(a)],[(i-2)*.015,.10+.34*math.sin(a),-.26-.40*math.cos(a)]],[.022,.030,.006],(PAINT,['#2f5a4e','#8a3a24'][i%2]),6)
    m.pop()
def gt1(k):
    q=GT[k];W,D,H,A=q['W'],q['D'],q['H'],(0,)+q['A'];nm=q['name']
    def g(lod):
        m=Mesh(1660+list(GT).index(k),lod);rg=m.rg;hc=A[1]/2;X1=hc+.36;ZI=D-1.75;YC=min(H-.22,A[2]+.62);shut=not q['p'];HC=.60 if k!='sjg' else .52
        for s in(1,-1):
            m.push(0,0,0,0 if s>0 else PI);face(m,-W,W,H,D,[A],rg,hc=HC,bat=.05,ybot=-1.6);vault(m,(0,A[1]+.024,A[2]+.012),ZI,D-.22);m.box(-W+.3,-2.6,D-1.2,W-.3,-1.5,D-.02,(GRAN,'#8d8577'),0,3)
            if not lod:
                vault(m,(0,A[1]+.12,A[2]+.06),D-.3,D+.02);t=np.linspace(0,PI,25);r0,r1,y0=hc,hc+.8,A[2]-hc
                for i in range(24):(c,s_),(d,e)=(math.cos(t[i]),math.sin(t[i])),(math.cos(t[i+1]),math.sin(t[i+1]));m.quad([c*r0,y0+s_*r0,D-.16],[c*r1,y0+s_*r1,D-.16],[d*r1,y0+e*r1,D-.16],[d*r0,y0+e*r0,D-.16],(GRAN,'#6e675d'),seg=1.)
            m.box(-X1-.4,-1.4,-ZI-.25,-X1-.06,YC,ZI+.25,(GRAN,'#6e675d'),0,2)
            n=12;t=np.linspace(0,PI,n+1);R=hc;yy=A[2]-R
            for i in range(n):p,o=(math.cos(t[i])*R,yy+math.sin(t[i])*R),(math.cos(t[i+1])*R,yy+math.sin(t[i+1])*R);m.quad([p[0],p[1],ZI],[o[0],o[1],ZI],[o[0],YC,ZI],[p[0],YC,ZI],(GRAN,'#b4ac9e'),seg=1.5)
            for e in(1,-1):a,b=sorted((e*R,e*X1));m.quad([b,-1.4,ZI],[a,-1.4,ZI],[a,YC,ZI],[b,YC,ZI],(GRAN,'#b4ac9e'),seg=1.5)
            m.pop();e_=.02 if lod else 0;m.push(0,0,0,s*PI/2);face(m,-D+e_,D-e_,H,W,[],rg,hc=HC,bat=.05,ybot=-1.6);m.pop();m.push(0,0,0,-s*PI/2)
            if lod:m.box(-ZI,-1.4,-X1-.4,ZI,YC,-X1,(GRAN,ST),0,3)
            else:[crs(m,-ZI,ZI,j*.6,(j+1)*.6 if j<int(YC/.6) else YC+.1,-X1+rg.normal(0,.006),rg,None,.8,1.6,.5,ST if rg.random()>.3 else OLD,.008) for j in range(-2,int(YC/.6)+1)]
            m.pop();z0,z1=(ZI,D) if s>0 else(-D,-ZI);m.solid(-W,z0,-hc,z1,-3,H-.05);m.solid(hc,z0,W,z1,-3,H-.05);m.solid(*((-W,-ZI,-X1,ZI) if s<0 else (X1,-ZI,W,ZI)),-3,H-.05)
            m.box(-W-.10,H-.16,s*(D+.10)-(.5 if s>0 else 0),W+.10,H+.04,s*(D+.10)+(.5 if s<0 else 0),(GRAN,ST),0,2,ax=0) if lod else crs_(m,-W-.08,W+.08,H-.16,H+.03,s*(D+.10),rg,s);m.push(0,0,0,s*PI/2);m.box(-D-.05,H-.16,W-.4,D+.05,H+.03,W+.10,(GRAN,'#c4bcae'),.03 if not lod else 0,1.,ax=0);m.pop()
        n=10 if not lod else 1
        for i in range(n):w=2*ZI/n;m.box(-X1,YC,-ZI+i*w+.004,X1,YC+.06,-ZI+(i+1)*w-.004,(PAINT,'#2f5a5e') if not shut else (PLANK,'#6d5a44'),.004,1.,ax=0)
        if not shut:
            h=min(X1,ZI)-.24;pk=q.get('paint','dragon');art(m,[-h,YC-.006,-h],[h,YC-.006,-h],[h,YC-.006,h],[-h,YC-.006,h],pk,seg=1.);[m.box(-X1,YC-.16,s*(ZI-.14)-.13,X1,YC,s*(ZI-.14)+.13,(PAINT,GRN),.012,.8,ax=0) for s in(1,-1)]
            for e in(1,-1):a,b=sorted((e*X1,e*(X1-.24)));m.box(a,YC-.16,-ZI+.27,b,YC,ZI-.27,(PAINT,GRN),.012,.8,ax=2)
        leaf=min(YC-.10,A[2]+.42)
        if shut: # both leaves closed and barred on the inside
            m.push(0,.07,ZI-.16);gleaf(m,-hc-.2,-.006,leaf,rg);gleaf(m,.006,hc+.2,leaf,rg);m.box(-hc-.3,1.35,-.42,hc+.3,1.62,-.18,(PLANK,'#7a6246'),.02,.9,ax=0);[m.box(x-.09,1.2,-.46,x+.09,1.8,-.16,(PLANK,'#5d4a36'),.012) for x in(-1.05,1.05)];m.pop();m.solid(-hc-.3,ZI-.6,hc+.3,ZI-.05,-1,6)
        else:
            m.push(-X1+.20,.07,ZI-.12,PI/2);gleaf(m,.0,hc+.2,leaf,rg);m.pop();m.push(X1-.20,.07,ZI-.12,-PI/2);gleaf(m,-hc-.2,0,leaf,rg);m.pop();m.solid(-X1,ZI-hc-.35,-X1+.3,ZI,-1,6);m.solid(X1-.3,ZI-hc-.35,X1,ZI,-1,6)
            if not lod:m.beam([-X1+.34,.06,-ZI+.25],[-X1+.14,4.0,-ZI+1.5],.20,.20,(PLANK,'#7a6246'),.02)
        for e in(1,-1):m.box(e*(X1-.32)-.28,-.2,ZI-.42,e*(X1-.32)+.28,.12,ZI+.06,(GRAN,'#ded5c8'),.03,.5)
        m.box(-hc,-.3,ZI-.02,hc,.09,ZI+.34,(GRAN,'#c8c0b2'),.03 if not lod else 0,.9,ax=0);m.floor(-hc,ZI-.1,hc,ZI+.4,.09);slabs(m,-hc-.02,-D-.7,hc+.02,-ZI,.03,rg,1.,OLD);slabs(m,-X1,-ZI,X1,ZI-.02,.03,rg,1.,OLD);slabs(m,-hc-.02,ZI+.34,hc+.02,D+.7,.03,rg,1.,OLD);m.floor(-X1,-D-.7,X1,D+.7,.03)
        # the top of the base with its parapets and the little gates to the wall walk
        m.floor(-W,-D,W,D,H);(ledgefloor(m,-W+.4,-D+.4,W-.4,D-.4,H+.004,.34) if not lod else m.quad([-W,H,D],[W,H,D],[W,H,-D],[-W,H,-D],(GRAN,'#8d857b'),seg=4))
        for s in(1,-1):
            m.push(0,0,s*(D-.30));pline(m,2*W-.2,H,1.16,rg);m.pop()
            for z0,z1 in((-D+.55,-1.02),(.62,D-.55)):m.push(s*(W-.30),0,(z0+z1)/2,PI/2);pline(m,z1-z0,H,1.16,rg);m.pop()
            if shut:m.box(s*W-.6,H-.1,-.86,s*W+.6,H+.03,.46,(GRAN,'#cfc7b8'),.02 if not lod else 0,.7);continue
            for z in(-1.02,.62):m.box(s*(W-.30)-.24,H,z-.17,s*(W-.30)+.24,H+2.06,z+.17,(GRAN,BRK),.012 if not lod else 0,.6);m.solid(s*(W-.30)-.25,z-.18,s*(W-.30)+.25,z+.18,H-1,H+2.1)
            m.box(s*(W-.30)-.16,H+1.98,-1.2,s*(W-.30)+.16,H+2.16,.80,LOGD,.01 if not lod else 0,.7,ax=2);m.push(s*(W-.30),0,-.2,PI/2);Hs.cap(m,2.5,H+2.26,.52);m.push(-.66,H+.03,.12,PI/2-.1);m.box(0,0,-.03,.62,1.88,.03,(PLANK,'#7a5c40'),.006,.6,ax=1);m.pop();m.pop();m.box(s*W-.6,H-.1,-.86,s*W+.6,H+.03,.46,(GRAN,'#cfc7b8'),.02 if not lod else 0,.7)
        if k in('chu','hyh') and not lod:[spout(m,x,H+.10,D+.04) for x in(-3.1,3.1)]
        if shut:topping(m,-W+.7,W-.7,-D+.65,D-.65,H-.02,rg,False);return m
        # pavilion: three bays by two, open on all sides
        w,d,hp=q['p'];b=H+.30;X=bay(3,w,1.22);Z=np.array([-d/2,0,d/2]);r=.24 if w>12 else .22;tier(m,-w/2-.72,w/2+.72,-d/2-.66,d/2+.66,b-H,H,rg);slabs(m,-w/2-.36,-d/2-.30,w/2+.36,d/2+.30,b,rg,.8)
        S,yc=outer(m,X,Z,w,d,b,hp,r,lambda sd,i:None,rg);n=q['n'];yax=dapo(m,S,yc,1) if n else ik(m,S,yc);roof(m,w,d,.3 if n else 0,yax,ov=q['ov'],hr=q['hr'],lift=.50,cin=.36,figs=(5 if n else 3) if not lod else 0,slope=.66,big=.86)
        for x in X[1:-1]:column(m,x,0,b,yc+.9,r+.02,head=None);beamz(m,-d/2+.15,-.2,yc-.36,x,.42,.28);beamz(m,.2,d/2-.15,yc-.36,x,.42,.28);m.box(x-.14,yc+.55,-d/2+.6,x+.14,yc+.92,d/2-.6,(PAINT,GRN),.012,.9,ax=2)
        for e in(0,2):artbox(m,X[e]+.24,yc-.36,-.11,X[e+1]-.24,yc,.11,'beam')
        artbox(m,X[1]+.24,yc-.36,-.11,X[2]-.24,yc,.11,'beam')
        for x,z in list(cols_(X,Z))+[(X[1],0),(X[2],0)]:m.solid(x-r,z-r,x+r,z+r,b-1,yc+1)
        a,c=X[1]+.32,X[2]-.32;umaru(m,a,-d/2+.2,c,d/2-.2,b+.012) if not lod else 0
        board_(m,nm,q['nh'],yc+.16+(.30 if n else .12),d/2+(.95 if n else .72),.20)
        if not lod:
            Gb.rack(m,X[0]+1.35,.35,b,PI/2,6);J.drum(m,X[2]+1.3,-.9,b,.42,'#8a2a20',.4)
            if k=='chu':
                hgt=.86;m.push((X[1]+X[2])/2,yc-.36-.55,-.02,PI);wd=hgt*257/92;m.box(-wd/2-.05,-hgt/2-.05,-.05,wd/2+.05,hgt/2+.05,-.004,(PAINT,'#4a2018'),.01);art(m,[-wd/2,-hgt/2,0],[wd/2,-hgt/2,0],[wd/2,hgt/2,0],[-wd/2,hgt/2,0],'t:gong',seg=9);m.pop();cock(m,X[2]+.3,yc-.48,d/2+.75)
            print(k,'pavilion floor',round(b,2),'eave beam',round(yc,2),'purlin',round(yax,2))
        return m
    return g
def ogd(lod): # the water gate beside Hongjimun: five arches, 26.72 m long, 5.23 m high. y=0 is the bed of the stream
    m=Mesh(1680,lod);rg=m.rg;W,D,H=13.36,3.4,5.23;aw,ah=3.76,2.78;st=5.05;A=[(( i-2)*st,aw,ah) for i in range(5)];n=int(round(H/.56))
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);face(m,-W,W,H,D,A,rg,hc=.56,bat=.03,ybot=-1.6);[vault(m,(a[0],a[1]+.024,a[2]+.012),0,D-.2) for a in A]
        for i in range(6): # piers between the arches, pointed against the water on the upper side
            x=(i-2.5)*st
            if 0<i<5 and s<0:m.push(x,0,D);m.poly([(-.62,0),(.62,0),(0,.95)],1.7,(GRAN,'#c0b6a4'),.03) if 0 else m.box(-.62,-1.2,-.1,.62,1.5,.55,(GRAN,'#c0b6a4'),.04 if not lod else 0,1.,ax=0);m.box(-.40,-1.2,.5,.40,1.35,.95,(GRAN,'#b8ad9a'),.05 if not lod else 0,1.,ax=0);m.pop()
        m.pop();m.push(0,0,0,s*PI/2);face(m,-D,D,H,W,[],rg,hc=.56,bat=.03,ybot=-1.6);m.pop();m.push(0,0,s*(D-.42));pline(m,2*W-.2,H,1.10,rg);m.pop()
    m.floor(-W,-D,W,D,H);m.quad([-W,H,D],[W,H,D],[W,H,-D],[-W,H,-D],(GRAN,'#8d857b'),seg=4) if lod else slabs(m,-W+.1,-D+.1,W-.1,D-.1,H+.01,rg,1.,OLD)
    for i in range(6):x=(i-2.5)*st;a,b=(x-(st-aw)/2 if i else -W),(x+(st-aw)/2 if i<5 else W);m.solid(a,-D,b,D,-3,H-.05)
    m.solid(-W,-D,W,D,ah+.2,H-.05);return m
def bst(lod,fire=False): # one of the five beacons: a drum of rough stone with a chimney; fire hole towards the city
    m=Mesh(1690,lod);rg=m.rg
    def ring(r0,r1,y0,y1,n,hc,cols,gap=None):
        k=max(1,int(round((y1-y0)/hc)));h=(y1-y0)/k
        for j in range(k):
            r=r0+(r1-r0)*(j+.5)/k;c=int(n*r/r0) if not lod else 10;o=rg.uniform(0,6)
            for i in range(c):
                a=o+(i+rg.uniform(-.08,.08))*2*PI/c;y=y0+j*h
                if gap and abs((a-PI+PI)%(2*PI)-PI)<gap and y<.95:continue
                w=2*PI*r/c;m.push(math.sin(a)*r,0,math.cos(a)*r,a);m.box(-w/2+.006,y+.005,-.34,w/2-.006,y+h-.005,rg.normal(0,.012),(GRAN,lin(rg.choice(cols))*rg.uniform(.8,1.08)),.03 if not lod else 0,1.,skip='z-');m.pop()
    C=['#b5aa96','#a89c87','#c0b5a1','#9c917e'];m.lathe([(1.40,-.8),(1.34,1.5),(0,1.52)],(EARTHW,'#8c8069'),20 if not lod else 10);ring(1.72,1.60,-.9,1.55,17,.31,C,.30);m.lathe([(1.66,1.55),(1.72,1.62),(1.70,1.74),(1.2,1.78)],(GRAN,'#bdb29e'),28 if not lod else 10);ring(1.18,.78,1.72,3.9,13,.27,C)
    m.lathe([(1.10,1.7),(.70,3.9),(.44,3.92),(.44,2.6),(0,2.6)],(EARTHW,'#4a4238'),18 if not lod else 8);m.lathe([(.84,3.88),(.88,3.94),(.86,4.06),(.46,4.08),(.42,3.7)],(GRAN,'#b9ae9a'),24 if not lod else 8)
    m.push(0,0,0,PI);m.quad([-.42,-.1,1.36],[.42,-.1,1.36],[.42,.95,1.36],[-.42,.95,1.36],(STONE,'#1b1713'),seg=1);m.box(-.72,.92,1.2,.72,1.16,1.76,(GRAN,'#c4b9a5'),.03 if not lod else 0,1.);[m.box(*sorted((e*.44,e*.68))[:1],-.4,1.2,sorted((e*.44,e*.68))[1],.92,1.74,(GRAN,'#b8ad99'),.03 if not lod else 0,1.) for e in(1,-1)];m.pop()
    m.solid(-1.45,-1.45,1.45,1.45,-1,4)
    if fire: # the one fire of a peaceful evening, laid on brushwood in the mouth of the chimney
        [m.tube([[math.cos(a)*.40,3.95,math.sin(a)*.40],[-math.cos(a)*.12,4.42+.1*(i%3),-math.sin(a)*.12]],.028,(PLANK,'#3a2a1e'),5) for i,a in enumerate(np.linspace(0,6.283,8)[:-1])]
        m.lathe([(.34,4.02),(.22,4.10),(0,4.13)],(GLOW,'#ff7a28'),10);m.lamps.append([0,4.5,0,3.])
        for i in range(3):a=i*PI/3;c,s_=math.cos(a)*.2,math.sin(a)*.2;m.poly3 if 0 else m.add([[-c,4.08,-s_],[c,4.08,s_],[c*.25,4.75-.1*i,s_*.25]],[[-s_*5,0,c*5]]*3,[[.5,.5]]*3,[[0,1,2]],(GLOW,'#ff9a3c'))
    return m
def sye(lod): # funeral bier set down on its trestles: a small house of cloth on two long poles
    m=Mesh(1691,lod);rg=m.rg;WD=(PLANK,'#8a6a48');n=10 if not lod else 5
    for x in(-.62,.62):m.tube([[x,.62,-2.9],[x,.62,2.9]],.055,WD,n)
    for z in(-2.3,-1.45,-.6,.6,1.45,2.3):m.tube([[-1.05,.72,z],[1.05,.72,z]],.042,WD,n)
    for z in(-1.5,1.5):[m.beam([x*1.0,-.1,z],[x*.7,.60,z],.07,.07,WD,.006) for x in(-1,1)];m.box(-.75,.52,z-.04,.75,.60,z+.04,WD,.006,.8,ax=0)
    m.box(-.50,.78,-1.25,.50,.90,1.25,(PAINT,'#7a2a22'),.01,.8,ax=2);m.box(-.40,.90,-1.12,.40,1.42,1.12,(CLOTH,'#e9e2d2'),.02,.8)
    for i,z in enumerate(np.linspace(-1.12,1.12,6)):[m.tube([[x,.9,z],[x,1.72,z]],.022,(PAINT,'#2f5a4e' if i%2 else '#a33a2a'),6) for x in(-.48,.48)]
    for s in(1,-1): # curtains of blue, red and white
        for i in range(10):z=-1.12+i*.224;m.quad([s*.485,1.36,z],[s*.485,1.36,z+.21],[s*.485,1.66,z+.21],[s*.485,1.66,z],(CLOTH,['#33527a','#efe8da','#a33a2a','#efe8da'][i%4]),seg=1.)
    H=[(-.72,1.66),(-.5,1.80),(-.2,1.95),(0,2.0),(.2,1.95),(.5,1.80),(.72,1.66)];z=np.linspace(-1.45,1.45,7 if not lod else 2);G=np.stack([np.stack([np.full(len(z),x),y+.05*np.abs(z/1.45)**2,z],-1) for x,y in H],0);m.grid(G,np.stack([G[...,0],G[...,2]],-1)*1.2,(CLOTH,'#f1eadb'),flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0);m.grid(G-[0,.02,0],np.stack([G[...,0],G[...,2]],-1),(CLOTH,'#cfc6b4'),flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]>0)
    for s in(1,-1):
        m.push(0,1.66,s*1.45,0 if s>0 else PI);m.poly([(-.74,0),(.74,0),(.52,.15),(.2,.32),(0,.40),(-.2,.32),(-.52,.15)],.03,(PAINT,'#2f6a5a'),.004);m.poly([(-.3,.05),(.3,.05),(.12,.24),(0,.28),(-.12,.24)],.045,(PAINT,'#b8402e'),.004);m.pop();[m.tube([[x,1.68,s*1.45],[x,1.30,s*1.47]],[.018,.034],(CLOTH,'#a33a2a' if x>0 else '#33527a'),6) for x in(-.7,.7)]
    m.solid(-.7,-1.5,.7,1.5,-1,1.9);return m
def stq(H,n):return lambda l:Nd.stp(l,1700+n,H,n)
KIND_=dict(wta=wbody('t',1),wtb=wbody('t',2),wsa=wbody('s',3),wsb=wbody('s',4),wja=wbody('j',5),wjb=wbody('j',6),wma=wbody('m',7),wmb=wbody('m',8),wpa=wpar(WL,1),wpb=wpar(WL,2),wph=wpar(WL/2,3),
 isa=ins('i:sang',.30,1.02,1650),igy=ins('i:gyeong',.30,.90,1651),ogd=ogd,bst=bst,bsf=lambda l:bst(l,True),sye=sye,sta=stq(5.8,25),stb=stq(5.2,22),wod=Sj.wood,**{k:gt1(k) for k in GT})
ALSO=('gdh','flg','ntb','hut','hhb','hha','crt','jig','jar','fwd','psn') # as at the other gates
def build(kind='wsa',lod=0):
    if kind in ALSO:return Dg.build(kind,lod)
    o=Nd.face,Nd.crs_;m=KIND_[kind](lod)
    if kind in GT:
        for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
        for i,(pn,ar,M,o,cc) in enumerate(m.inst):
            if pn in KP or pn in GOODS or pn in('pbrick','gplate','wgrass'):continue
            p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_n',(p,n,u,c,t),M,o,cc)
    return m
