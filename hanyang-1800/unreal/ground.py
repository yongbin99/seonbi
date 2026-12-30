"""The ground of the market quarter for Unreal: trodden streets with ruts, puddles and side ditches, the stream beds, water. python3 unreal/ground.py -> $HANYANG_WORK/b/U_*.pkl
Layer 150 is the ground material: its three numbers are mud, loose earth and wetness (0 to 1), not a colour. Layer 153 is water."""
import json,math,os,pickle,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);W=os.environ.get('HANYANG_WORK',ROOT+'/work');B=W+'/b/'
L=json.load(open(HERE+'/layout.json'));WD=json.load(open(ROOT+'/jongno/data/world.json'));G=[dict(g,y=np.array(g['y'],float).reshape(g['nz'],g['nx'])/100) for g in L['ground']]
sst=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(v,float)-a)/(b-a),0,1))
def base(x,z,k=0):
    g=G[k];n,m=g['nx'],g['nz'];i=np.clip((np.asarray(x,float)-g['x0'])/g['d'],0,n-1.001);j=np.clip((np.asarray(z,float)-g['z0'])/g['d'],0,m-1.001);a=i.astype(int);b=j.astype(int);u=i-a;v=j-b;y=g['y'];return y[b,a]*(1-u)*(1-v)+y[b,a+1]*u*(1-v)+y[b+1,a]*(1-u)*v+y[b+1,a+1]*u*v
_r=np.random.default_rng(7);_K=_r.uniform(0,6.28,(7,4));_A=_r.uniform(0,6.28,7)
def noise(x,z,s,k=0): # smooth hills between about -1 and 1, s metres apart
    o=0
    for i in range(5):a=_A[i]+k*1.7;f=(1,1.31,1.77,.71,2.3)[i]*2.2/s;o=o+np.sin((x*math.cos(a)+z*math.sin(a))*f+_K[i,0]+k+1.3*np.sin((z*math.cos(a)-x*math.sin(a))*f*.7+_K[i,1]))/(1,1.3,1.8,1.2,2.4)[i]
    return o/2.6
def road(w):r=max((r for r in L['roads'] if r[0]==w),key=lambda r:len(np.ravel(r[1])));return np.array(r[1],float).reshape(-1,2)
def fine(p,step): # even points along a line, corners rounded a little
    l=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=np.linspace(0,l[-1],int(l[-1]/step)+1);q=np.c_[np.interp(s,l,p[:,0]),np.interp(s,l,p[:,1])];k=max(1,int(6/step));e=np.pad(q,((k,k),(0,0)),'edge');c=np.cumsum(np.r_[[[0,0]],e],0);return (c[2*k+1:]-c[:-2*k-1])/(2*k+1)
def clip(p,f):l=np.array([f(*q) for q in p]);i=np.where(l)[0];return p[i[0]:i[-1]+1]
JL=clip(fine(road(18),.5),lambda x,z:-352<x<600);NL=clip(fine(road(16),.5),lambda x,z:10<z<300)
def near(line,x,z): # signed distance from a line (positive to its right hand, south of an eastward street) and the way along it
    from scipy.spatial import cKDTree
    x=np.asarray(x,float);z=np.asarray(z,float);t=near.T.setdefault(id(line),cKDTree(line));_,i=t.query(np.c_[x.ravel(),z.ravel()]);i=np.clip(i,1,len(line)-2);d=line[i+1]-line[i-1];h=np.hypot(d[:,0],d[:,1]);v=np.c_[x.ravel(),z.ravel()]-line[i];s=(d[:,0]*v[:,1]-d[:,1]*v[:,0])/h;a=(d*v).sum(1)/h+i*.5;return s.reshape(x.shape),a.reshape(x.shape),np.hypot(v[:,0],v[:,1]).reshape(x.shape)
near.T={}
# streams: centre line, half width, height of the bank, depth
ST=[]
for i in(0,5):s=WD['streams'][i];p=np.array(s['p']).reshape(-1,2);k=np.where((p[:,0]>-440)&(p[:,0]<700)&(p[:,1]>-150)&(p[:,1]<340))[0];ST.append(dict(p=p[k],g=np.array(s['g'])[k],w=np.array(s['w'])[k]/2,d=s['d'],main=i==0))
for s in ST:s['f']=fine(s['p'],.5);l=np.r_[0,np.cumsum(np.hypot(*np.diff(s['p'],axis=0).T))];q=np.linspace(0,l[-1],len(s['f']));s['fg']=np.interp(q,l,s['g']);s['fw']=np.interp(q,l,s['w'])
def stream(x,z): # how far inside a channel (negative = in it), which one, height of the bank there
    o=None
    for s in ST:
        _,a,d=near(s['f'],x,z);i=np.clip((a/.5).round().astype(int),0,len(s['f'])-1);e=d-s['fw'][i];o=(e,np.zeros(e.shape,int),s['fg'][i],s['fw'][i]) if o is None else (np.where(e<o[0],e,o[0]),np.where(e<o[0],1,o[1]),np.where(e<o[0],s['fg'][i],o[2]),np.where(e<o[0],s['fw'][i],o[3]))
    return o
DR=10.35;DN=8.9 # ditches: metres from the middle of Jongno and of Namdaemunno
r=np.random.default_rng(3);PU=[] # puddles: x, z, radius, depth
for ln,wd in((JL,7.5),(NL,5.5)):
    for i in range(20,len(ln)-20,1):
        if r.random()<.055:
            t=r.normal(0,.45)*wd;d=ln[i+5]-ln[i-5];d/=np.hypot(*d);PU.append((ln[i,0]-d[1]*t,ln[i,1]+d[0]*t,r.uniform(.35,1.5)**1.0,r.uniform(.035,.075)))
PU=[p for p in PU if stream(np.array([p[0]]),np.array([p[1]]))[0][0]>4];PU=np.array(PU)
def lanes(x,z): # nearness to any smaller lane, 0..1
    o=np.zeros(np.shape(x))
    for w,p in L['roads']:
        if w>=16:continue
        p=np.array(p,float).reshape(-1,2)
        if (p[:,0].max()<-372)or(p[:,0].min()>735)or(p[:,1].min()>385)or(p[:,1].max()<-345):continue
        for a,b in zip(p[:-1],p[1:]):
            if max(a[0],b[0])<-375 or min(a[0],b[0])>735 or max(a[1],b[1])<-345 or min(a[1],b[1])>385:continue
            i0,i1=[int(np.clip((v+370)/2,0,x.shape[1]-1)) for v in(min(a[0],b[0])-w,max(a[0],b[0])+w)];j0,j1=[int(np.clip((v+340)/2,0,x.shape[0]-1)) for v in(min(a[1],b[1])-w,max(a[1],b[1])+w)]
            X,Z=x[j0:j1+1,i0:i1+1],z[j0:j1+1,i0:i1+1];d=b-a;t=np.clip(((X-a[0])*d[0]+(Z-a[1])*d[1])/max(d@d,1e-9),0,1);e=np.hypot(X-a[0]-d[0]*t,Z-a[1]-d[1]*t);o[j0:j1+1,i0:i1+1]=np.maximum(o[j0:j1+1,i0:i1+1],1-sst(w*.35,w*.6+1,e))
    return o
def street(x,z): # height of the ground and (mud, loose, wet) in the streets
    x=np.asarray(x,float);z=np.asarray(z,float);y=base(x,z);sj,aj,dj=near(JL,x,z);sn,an,dn=near(NL,x,z);inJ=dj<14.9;o=np.zeros(x.shape);mud=np.zeros(x.shape);loose=np.zeros(x.shape);wet=np.zeros(x.shape)
    for s,a,d,half,D,m,nam in((sj,aj,dj,9.6,DR,inJ,0),(sn,an,dn,8.0,DN,~inJ&(dn<12.9),1)):
        t=np.abs(s);e=1-sst(half+.6,half+2.6,t);k=1-sst(0,half*.8,t);q=np.zeros(x.shape)
        for c,ph in((-2.6,0),(.4,2.),(3.1,4.)): # pairs of wheel tracks that wander and fade
            f=.45+.55*sst(-.35,.35,noise(a,a*.0+ph*9,23,3+ph))
            for g in(-.62,.62):v=(s-c-1.3*np.sin(a*.041+ph)-.5*np.sin(a*.13+ph*2)-g)/.13;q=q+f*(-.040*np.exp(-v*v)+.014*np.exp(-(np.abs(v)-1.75)**2*1.6))
        q=q*e+(.022*noise(x,z,1.6)+.014*noise(x,z,.62,1)+.007*noise(x,z,.28,2))*np.maximum(e,.3)+.035*k-.02
        gap=np.zeros(x.shape) if nam else ((s>0)&(np.abs(x-8.5)<19.5)).astype(float) # the mouth of Namdaemunno has no ditch
        c=1-sst(.17,.30,np.abs(t-D-.04*np.sin(a*.4)))
        q=q-.36*c*(1-gap)*(1 if not nam else sst(0,3,z-27));mu=np.clip(.42+.55*noise(x,z,7,5)+.25*k+.3*noise(x,z,2.2,6),0,1)*np.maximum(e,.25);o=np.where(m,q,o);mud=np.where(m,np.maximum(mu,c*(1-gap)),mud);loose=np.where(m,np.clip(.35-.5*noise(x,z,5,8)+.5*sst(half-2,half+1,t),0,1),loose);wet=np.where(m,np.clip(.9*c*(1-gap)+.5*np.clip(noise(x,z,9,9)-.25,0,1),0,1),wet)
    if len(PU):
        from scipy.spatial import cKDTree
        t=street.__dict__.setdefault('T',cKDTree(PU[:,:2]));dd,ii=t.query(np.c_[x.ravel(),z.ravel()],k=3);dd=dd.reshape(*x.shape,3);ii=ii.reshape(*x.shape,3)
        for j in range(3):p=PU[ii[...,j]];rr=dd[...,j]/p[...,2]*(1+.22*noise(x,z,1.1,11));b=1-sst(.35,1.12,rr);o=o-p[...,3]*b;w=1-sst(.75,1.7,rr);wet=np.maximum(wet,w);mud=np.maximum(mud,w*.9)
    ex=1-sst(12.6,14.6,np.minimum(dj,dn+2.0));return y+o*ex+.004,np.clip(mud*ex+.25*(1-ex),0,1),np.clip(loose*ex+.6*(1-ex),0,1),np.clip(wet*ex,0,1)
def strip(line,T,f,keep=None,uvs=2.0): # sheet along a line, T: distances across; f(X,Z)->Y,three numbers
    d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None];X=line[:,0:1]-d[:,1:2]*T[None];Z=line[:,1:2]+d[:,0:1]*T[None];Y,a,b,c=f(X,Z);P=np.stack([X,Y,Z],-1);N=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0));N/=np.linalg.norm(N,axis=-1,keepdims=True);N*=np.sign(N[...,1:2]+1e-9);n,m=X.shape;i=(np.arange(n-1)[:,None]*m+np.arange(m-1));t=np.stack([np.stack([i,i+1,i+m+1],-1),np.stack([i,i+m+1,i+m],-1)],2)
    if keep is not None:k=keep(X,Z);k=k[:-1,:-1]&k[1:,:-1]&k[:-1,1:]&k[1:,1:];t=t[k]
    return clean(P.reshape(-1,3),N.reshape(-1,3),np.stack([X,Z],-1).reshape(-1,2)/uvs,np.stack([a,b,c,np.full(a.shape,350.)],-1).reshape(-1,4),t.reshape(-1,3))
def clean(p,n,u,c,t):i,q=np.unique(t.ravel(),return_inverse=True);return p[i],n[i],u[i],c[i],q.reshape(-1,3)
BED=np.array([[0,-3.22],[.4,-3.14],[.6,-3.04],[.72,-2.96],[.84,-2.88],[.93,-2.80],[1,-2.74]])
def bed(X,Z):
    e,k,g,w=stream(X,Z);u=np.clip((e+w)/w,0,1);y0=g+np.interp(u,BED[:,0],BED[:,1])+.05*noise(X,Z,3.,2)+.03*noise(X,Z,1.1,4);y1=g-1.42-.12*(1-u*u)+.04*noise(X,Z,1.3,4);b=np.where(k==0,y0,y1);wl=np.where(k==0,g-3.0,g-1.33);y=np.where(e<0,b,base(X,Z)+.012-.02*(e<.4));dry=sst(0,.16,b-wl);return y,np.where(e<0,1-.6*dry,.3),np.where(e<0,dry*.8,.6),np.where(e<0,1-dry*.85,0)
def sheet(k): # wide ground, let down wherever a finer sheet lies on it
    g=G[k];x=g['x0']+np.arange(g['nx'])*g['d'];z=g['z0']+np.arange(g['nz'])*g['d'];X,Z=np.meshgrid(x,z);Y=g['y'].copy()
    if k==0:
        dj=near(JL,X,Z)[2];dn=near(NL,X,Z)[2];e,_,gg,w=stream(X,Z);dip=np.where((dj<12.4)|((dn<10.4)&(Z>12)),.7,0);inn=(X>JL[0,0]+3)&(X<JL[-1,0]-3)|(dn<10.4)&(Z<297);Y=Y-dip*inn-np.where(e<.9,4.2,0);ln=lanes(X,Z);mud=np.clip(.25+.55*ln*(.7+.5*noise(X,Z,8,5))+.2*noise(X,Z,14,2),0,1);loose=np.clip(.75-.6*ln,0,1);wet=np.clip(.55*ln*(noise(X,Z,9,3)-.1),0,1)
    else:i=G[0];hide=(X>i['x0']+30)&(X<i['x0']+(i['nx']-1)*i['d']-30)&(Z>i['z0']+30)&(Z<i['z0']+(i['nz']-1)*i['d']-30);Y=Y-5*hide;mud=np.full(X.shape,.2);loose=np.full(X.shape,.7);wet=np.zeros(X.shape)
    dx=np.gradient(Y,g['d'],axis=1);dz=np.gradient(Y,g['d'],axis=0);N=np.stack([-dx,np.ones_like(Y),-dz],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);n,m=g['nx'],g['nz'];i=(np.arange(m-1)[:,None]*n+np.arange(n-1)).ravel();T=np.r_[np.c_[i,i+n,i+1],np.c_[i+1,i+n,i+n+1]];C=np.stack([mud,loose,wet,np.full(X.shape,350.)],-1)
    if k:
        st,rk=wild(X,Z,Y,dx,dz);C[...,:3]=(np.array([.38,.34,.28])*(1-st[...,None])+np.array([.075,.085,.040])*st[...,None])*(1-rk[...,None])+np.array([.52,.49,.44])*rk[...,None];C[...,3]=9 # far hills: undergrowth and pale granite
    if 0:st=np.clip((np.hypot(dx,dz)-.06)/.2,0,1)*(np.hypot(X,Z)>450);C[...,:3]=np.array([.40,.37,.32])*(1-st[...,None])+np.array([.10,.14,.06])*st[...,None];C[...,3]=9 # far hills keep the plain tinted earth
    return np.stack([X,Y,Z],-1).reshape(-1,3),N.reshape(-1,3),np.stack([X,Z],-1).reshape(-1,2)/(2.0 if not k else 9.),C.reshape(-1,4),T
def wild(X,Z,Y,dx,dz): # how wooded the far ground is, how much of it bare rock
    s=np.hypot(dx,dz);w=np.clip((s-.05)/.10,0,1)*np.clip((np.hypot(X,Z)-520)/150,0,1);n=noise(X,Z,420,3)+.6*noise(X,Z,170,6);r=np.clip((s-.42+.10*n)/.16,0,1)*np.clip((Y-110)/60,0,1);return w*np.clip(.80+.55*n,.15,1),r*w
def pines(): # groups of trees for the far hills, 22 m across, solid and light: name -> (points ...)
    for k in range(4):
        r=np.random.default_rng(60+k);O=[[],[],[],[],[]];o=0;a=np.linspace(0,2*np.pi,10)[:-1]
        for i in range(8):
            q=np.sqrt(r.random())*11;b=r.uniform(0,6.28);cx,cz=q*math.cos(b),q*math.sin(b);H=r.uniform(6,11);col=np.array([.052,.075,.030] if k<3 else [.095,.120,.040])*r.uniform(.7,1.35)
            for j in range(4 if k<3 else 3): # flat-topped tiers of a pine, round heads of oaks
                R=(r.uniform(2.0,3.4) if j else r.uniform(2.6,3.6));e=.42 if k<3 else .8;y=H-(j*r.uniform(1.2,1.9) if k<3 else j*.9);x0,z0=cx+r.normal(0,.9)*(j>0),cz+r.normal(0,.9)*(j>0);V=[];C=[]
                for h,s in((-.55,.55),(-.15,1.),(.35,.86),(.80,.45)):u=s*R*(1+r.normal(0,.13,9));V+=[(x0+math.cos(t)*m,y+h*R*e+r.normal(0,.12),z0+math.sin(t)*m) for t,m in zip(a,u)];C+=[(.55+.5*(h+.55))]*9
                V+=[(x0,y+R*e*.98,z0),(x0,y-R*e*.6,z0)];C+=[1.2,.45];V=np.array(V);t=[]
                for l in range(3):
                    for g in range(9):p,q_=l*9+g,l*9+(g+1)%9;t+=[(p,p+9,q_),(q_,p+9,q_+9)]
                t+=[(27+g,36,27+(g+1)%9) for g in range(9)]+[(g,(g+1)%9,37) for g in range(9)];t=np.array(t);N=V-[x0,y-R*e*.3,z0];N/=np.linalg.norm(N,axis=1,keepdims=True)
                for l,v in zip(O,(V,N,np.c_[V[:,0]+V[:,1]*.5,V[:,2]+V[:,1]*.6]/3.,np.c_[col[None]*np.array(C)[:,None],np.full(len(V),255.)],t+o)):l.append(v)
                o+=len(V)
            V=np.array([[cx+.16*math.cos(t),h,cz+.16*math.sin(t)] for h in(-6.,H-1) for t in a[::3]]);t=np.array([(0,3,1),(1,3,4),(1,4,2),(2,4,5),(2,5,0),(0,5,3)])
            for l,v in zip(O,(V,(V-[cx,0,cz])*[1,0,1]/.16,V[:,[0,1]]/3,np.tile([.12,.075,.045,255.],(6,1)),t+o)):l.append(v)
            o+=6
        save(f'F_{k}',tuple(map(np.concatenate,O)))
def roofs(): # a block of small houses as seen from far off, 26 m across: F_4 thatch, F_5 with some tiled roofs
    for k in(4,5):
        r=np.random.default_rng(k);O=[[],[],[],[],[]];o=0
        for i in range(9):
            cx,cz=(i%3-1)*8.6+r.normal(0,.7),(i//3-1)*8.6+r.normal(0,.7);t=r.choice([0,np.pi/2])+r.normal(0,.12);tile=k==5 and r.random()<.5;w,d=r.uniform(3.0,4.2),r.uniform(1.9,2.4);h=r.uniform(1.9,2.3);e=.65;R=h+r.uniform(1.3,1.8);c,s=math.cos(t),math.sin(t)
            if r.random()<.10:continue
            f=[(x,y,z) for y,q in((-3,0),(h,0)) for x,z in((-w,-d),(w,-d),(w,d),(-w,d))]+[(x*(1+e/w),h-.25,z*(1+e/d)) for x,z in((-w,-d),(w,-d),(w,d),(-w,d))]+[(x*(1+e/w*.4),h+(R-h)*.62,z*.50) for x,z in((-w*.86,-d),(w*.86,-d),(w*.86,d),(-w*.86,d))]+[(-w*.62,R,0),(w*.62,R,0)]
            q=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(8,9,13,12),(9,10,14,13),(10,11,15,14),(11,8,12,15),(12,13,17,16),(14,15,16,17)];T=[g for a,b,c_,d_ in q for g in((a,b,c_),(a,c_,d_))]+[(13,14,17),(15,12,16)];col=[(.42,.37,.29)]*12+([(.075,.080,.085)]*20 if tile else [np.array([.30,.25,.17])*r.uniform(.7,1.2)]*20)
            V=np.array(f)
            for g,cc in zip([q_ for q_ in T],[col[0]]*8+[col[-1]]*20):
                P=V[list(g)];N=np.cross(P[1]-P[0],P[2]-P[0]);N/=np.linalg.norm(N)+1e-9;mid=P.mean(0)-[0,1.2,0];fl=N@mid<0;N=-N if fl else N;P=P[::-1] if fl else P;M=lambda a:np.c_[a[:,0]*c+a[:,2]*s,a[:,1],-a[:,0]*s+a[:,2]*c];W_=M(P)+[cx,0,cz]
                for l,v in zip(O,(W_,M(np.tile(N,(3,1))),W_[:,[0,2]]/3,np.tile([*cc,255.],(3,1)),np.array([[0,1,2]])+o)):l.append(v)
                o+=3
        save(f'F_{k}',tuple(map(np.concatenate,O)))
def town(): # the rest of the town inside the walls, beyond the finely modelled quarter
    g=np.arange(-2000,2001,27.);r=np.random.default_rng(4);X,Z=[v.ravel()+r.normal(0,2.2,v.size) for v in np.meshgrid(g,g)];e=25.;y=base(X,Z,1);s=np.hypot(base(X+e,Z,1)-base(X-e,Z,1),base(X,Z+e,1)-base(X,Z-e,1))/50;near_=(X>-385)&(X<745)&(Z>-355)&(Z<395);k=(np.hypot(X/1.12,Z)<1650)&(s<.105)&~near_&(r.random(X.size)<.86)&~((np.abs(X+330)<330)&(Z<-300)&(Z>-1000)) # open ground of the old palace left free
    return [['F_%d'%(4+(r.random()<.35)),round(float(a),1),round(float(b),2),round(float(c),1),round(float(r.normal(0,.12)),2),round(float(r.uniform(.92,1.08)),2)] for a,b,c in zip(X[k],y[k],Z[k])]
def hills(n=60000): # where they stand: [model, x, y, z, turn, size]
    g=G[1];r=np.random.default_rng(8);x,z=r.uniform(-3900,3900,(2,n*6));k=np.hypot(x,z)<3900;x,z=x[k],z[k];e=25.;y=base(x,z,1);dx=(base(x+e,z,1)-base(x-e,z,1))/50;dz=(base(x,z+e,1)-base(x,z-e,1))/50;w,rk=wild(x,z,y,dx,dz);i=np.where((r.random(len(x))<w*(1-.85*rk))&(y>1))[0]
    P=[(-200,0),(60,0),(330,0),(0,150),(560,0)];see=np.zeros(len(i),bool) # only slopes that can be seen from the streets
    for a,b in P:
        ey=float(base(a,b))+3;t=np.linspace(.12,.97,40)[:,None];X=a+(x[i]-a)*t;Z=b+(z[i]-b)*t;h=np.where((X>-340)&(X<700)&(Z>-300)&(Z<350),0,base(X,Z,1));see|=((h-ey)/t<(y[i]+12-ey)).all(0)
    i=i[see];print('groups of trees on the hills',len(i));i=i[:24000];return [['F_%d'%(3 if q<.22 else int(q*97)%3),round(float(x[j]),1),round(float(y[j]),2),round(float(z[j]),1),round(float(s*6.283),2),round(float(.8+.5*s),2)] for j,q,s in zip(i,r.random(len(i)),r.random(len(i)))]
def flat(line,half,y): # water along a stream
    d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None];P=[np.c_[line[:,0]-d[:,1]*half*q,y,line[:,1]+d[:,0]*half*q] for q in(-1,-.3,.3,1)];P=np.stack(P,1);n,m=P.shape[:2];i=(np.arange(n-1)[:,None]*m+np.arange(m-1)).ravel();return P.reshape(-1,3),np.tile([0,1.,0],(n*m,1)),P.reshape(-1,3)[:,[0,2]]/3,np.tile([.10,.11,.075,353.],(n*m,1)),np.r_[np.c_[i,i+1,i+m+1],np.c_[i,i+m+1,i+m]]
def puddles():
    O=[[],[],[],[],[]];o=0
    for x,z,q,d in PU:
        a=np.linspace(0,2*np.pi,25)[:-1];y=street(np.array([x]),np.array([z]))[0][0];R=q*1.3;s=street(x+np.cos(a)*R,z+np.sin(a)*R)[0];y=min(y+d*.55,s.min()+.004 if s.min()>y+.012 else np.percentile(s,25)-.004)
        if y<street(np.array([x]),np.array([z]))[0][0]+.008:continue
        P=np.r_[[[x,y,z]],np.c_[x+np.cos(a)*R,np.full(24,y),z+np.sin(a)*R]];i=np.arange(24)+1;t=np.c_[0*i,i%24+1,i]
        for l,v in zip(O,(P,np.tile([0,1.,0],(25,1)),P[:,[0,2]]/3,np.tile([.105,.085,.055,353.],(25,1)),t+o)):l.append(v)
        o+=25
    return tuple(map(np.concatenate,O))
def ditch(): # foul water lying in parts of the ditches
    O=[[],[],[],[],[]];o=0
    for ln,D,ok in((JL,DR,lambda x,z,s:not(s>0 and abs(x-8.5)<20.5)),(NL,DN,lambda x,z,s:z>30)):
        d=np.gradient(ln,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]
        for s in(1,-1):
            for a in range(0,len(ln)-60,60):
                q=ln[a:a+61:6];e=d[a:a+61:6];m=q[5]+np.array([-e[5][1],e[5][0]])*s*D
                if not ok(*m,s) or stream(np.array([m[0]]),np.array([m[1]]))[0][0]<20:continue
                y=base(m[0],m[1]);ys=base(q[:,0]-e[:,1]*s*D,q[:,1]+e[:,0]*s*D)-.27
                P=np.concatenate([np.c_[q[:,0]-e[:,1]*(s*D+w),ys,q[:,1]+e[:,0]*(s*D+w)] for w in(-.3,.3)]);n=len(q);i=np.arange(n-1);t=np.r_[np.c_[i,i+n,i+1],np.c_[i+1,i+n,i+n+1]]
                for l,v in zip(O,(P,np.tile([0,1.,0],(2*n,1)),P[:,[0,2]]/3,np.tile([.10,.10,.07,353.],(2*n,1)),t+o)):l.append(v)
                o+=2*n
    return tuple(map(np.concatenate,O))
def save(k,a):pickle.dump(tuple(np.asarray(v,float) if i<4 else np.asarray(v,np.int64) for i,v in enumerate(a)),open(B+k+'.pkl','wb'));print(f'{k:9s} {len(a[4]):7d} triangles',a[0].min(0).round(1),a[0].max(0).round(1),flush=True)
if __name__=='__main__':
    off=lambda X,Z:stream(X,Z)[0]>1.0;D=np.r_[-14.8,-13.6,-12.6,-11.6,-11.0,-10.72,-10.62,-10.54,-10.44,-10.35,-10.26,-10.16,-10.08,-9.98,-9.7,np.arange(-9.4,9.41,.235),9.7,9.98,10.08,10.16,10.26,10.35,10.44,10.54,10.62,10.72,11.0,11.6,12.6,13.6,14.8]
    a=len(JL)//4
    for i in range(4):save(f'U_jong{i}',strip(fine(JL[max(0,i*a-1):(i+1)*a+(1 if i<3 else 4)],.25) if 0 else np.stack([np.interp(np.arange(i*a,min(len(JL)-1,(i+1)*a)+.01,.5),np.arange(len(JL)),JL[:,j]) for j in(0,1)],1),D,street,off))
    E=DN;T=np.r_[-12.9,-12,-11,-10.2,-9.6,-9.27,-9.17,-9.09,-8.99,-8.9,-8.81,-8.71,-8.63,-8.53,-8.2,np.arange(-7.9,7.91,.235),8.2,8.53,8.63,8.71,8.81,8.9,8.99,9.09,9.17,9.27,9.6,10.2,11,12,12.9];ln=np.stack([np.interp(np.arange(0,len(NL)-.99,.5),np.arange(len(NL)),NL[:,j]) for j in(0,1)],1);save('U_nam',strip(ln,T,lambda X,Z:(lambda q:(q[0]-.006,)+q[1:])(street(X,Z)),lambda X,Z:off(X,Z)&(near(JL,X,Z)[2]>14.6)))
    for i,s in enumerate(ST):h=float(s['fw'].max());save(f'U_bed{i}',strip(np.stack([s['f'][::2,j] for j in(0,1)],1),np.unique(np.r_[np.linspace(-h-4,-h,7),np.linspace(-h,h,61 if i==0 else 21),np.linspace(h,h+4,7)]),bed));save(f'U_water{i}',flat(s['f'][::4],float(s['fw'].max())+.1,(s['fg'][::4]-(3.0 if s['main'] else 1.33))))
    pines();roofs();save('U_near',sheet(0));save('U_far',sheet(1));save('U_pud',puddles());save('U_ditch',ditch())
