import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# the rear garden of Changdeokgung about 1800. build(kind, lod)
from nae import *
import pkit,json as _j
from roof import Roof
_c0=pkit.cor_;pkit.cor_=lambda r:min(_c0(r),r.B*.86) # small roofs: the corner fans must fit
YAW=dict(F=0,B=PI,R=PI/2,L=-PI/2)
# ---- small helpers
def runs(m,t,cx,cy,sz,z=0,col=(GRAN,'#4a4038'),step=1.05,vert=False,n=40): # carved characters: rows of thin dark strips in the stone face
    if m.lod:return
    from PIL import Image,ImageDraw
    import os;sys_=__import__('sys');src=open(ROOT+'/blend/art2.py').read().split('\n');g={'__file__':ROOT+'/blend/art2.py'}
    global _FT
    if '_FT' not in globals():
        cut=[i for i,l in enumerate(src) if l.startswith('def glyph')][0];exec('\n'.join(src[:cut]),g);_FT=g['font']
    for i,c in enumerate(t):
        im=Image.new('L',(n*2,n*2));ImageDraw.Draw(im).text((n,n),c,font=_FT(c,n),fill=255,anchor='mm');a=np.asarray(im)>110;x0=cx+(0 if vert else (len(t)-1)/2*sz*step-i*sz*step);y0=cy+((len(t)-1)/2*sz*step-i*sz*step if vert else 0);q=sz/n;P=[];T_=[]
        for r in range(2*n):
            j=0;w=a[r]
            while j<2*n:
                if w[j]:
                    k=j
                    while k<2*n and w[k]:k+=1
                    b=len(P);X0,X1,Y0,Y1=x0+(j-n)*q,x0+(k-n)*q,y0+(n-r-1)*q,y0+(n-r)*q;P+=[[X0,Y0,z],[X1,Y0,z],[X1,Y1,z],[X0,Y1,z]];T_+=[[b,b+1,b+2],[b,b+2,b+3]];j=k
                else:j+=1
        if P:P=np.array(P);m.add(P,np.tile([0,0,1.],(len(P),1)),P[:,:2],T_,col)
def leafball(name,n,R,L,col,flower=None,nf=0,flat=.8): # small bush or tuft of real leaves
    def f(q):
        rg=np.random.default_rng(5+n);P=[];N=[];T_=[];C=[]
        for i in range(n):
            a,z=rg.uniform(0,6.283),rg.uniform(-.2,1);s=math.sqrt(max(0,1-z*z));d=np.array([s*math.cos(a),z,s*math.sin(a)]);r=R*rg.uniform(.45,1);c=d*r*[1,flat,1]+[0,R*flat*.55,0];u=rg.normal(size=3);u-=d*(u@d)*.8;u/=np.linalg.norm(u);v=np.cross(d,u);v/=np.linalg.norm(v)+1e-9;l=L*rg.uniform(.7,1.2);k=len(P);P+=[c-u*l*.5,c+v*l*.26+d*.01,c+u*l*.5,c-v*l*.26+d*.01];P+=P[k:k+4];nn=d*.8+np.array([0,.5,0]);nn/=np.linalg.norm(nn);N+=[nn]*4+[nn]*4;T_+=[[k,k+1,k+2],[k,k+2,k+3],[k+4,k+6,k+5],[k+4,k+7,k+6]];t=lin(col)*rg.uniform(.65,1.25)*np.array([rg.uniform(.85,1.2),1,rg.uniform(.7,1)]);C+=[t]*8
        P=np.array(P);A,o=q.st[-1];q.p.append(P);q.n.append(np.array(N));q.u.append(P[:,[0,2]]);q.c.append(np.c_[np.array(C),np.full(len(P),CLOTH)]);q.t.append(np.array(T_)+q.k);q.k+=len(P)
        for i in range(nf):a,z=rg.uniform(0,6.283),rg.uniform(.25,1);s=math.sqrt(1-z*z);q.lathe([(0,.05),(.05,.06),(.085,.03),(.05,-.02),(0,-.03)],(CLOTH,flower),7,s*math.cos(a)*R*.95,R*flat*(.55+z*.95),s*math.sin(a)*R*.95)
    return proto(f,name)
PEO=lambda c,i:leafball('peony%d'%i,58,.40,.19,'#4c7a3c',c,5)
BUS=lambda:leafball('bush',90,.55,.15,'#54803e')
def rowof(m,pr,O,s=(.8,1.2),tint=.15):
    if m.lod or not len(O):return
    rg=m.rg;m.scatter(pr,np.array([rotm(rg.uniform(0,6.28))*rg.uniform(*s) for _ in O]),np.array(O),tint=tint)
def fin(m,p,s=1.): # clay finial on a pointed roof
    m.push(*p);k=s
    m.box(-.30*k,-.34*k,-.30*k,.30*k,.16*k,.30*k,(LIME,'#f1ecdf'),.02,.4);m.box(-.36*k,.16*k,-.36*k,.36*k,.21*k,.36*k,(CLAY,'#c8c8c8'),.01);m.lathe([(0,1.12*k),(.03*k,1.08*k),(.055*k,1.0*k),(.03*k,.93*k),(.12*k,.84*k),(.19*k,.70*k),(.17*k,.56*k),(.09*k,.48*k),(.15*k,.44*k),(.24*k,.34*k),(.25*k,.27*k),(.20*k,.21*k),(0,.21*k)],(CLAY,'#b8b8b8'),20);m.pop()
def pyr(m,w,d,yax,ov=1.15,slope=.68,lift=.42,figs=3,p=.30,hh=.20):
    B=d/2+ov;A=w/2+ov;R=B*slope;q=(d/2)/B;y=yax+.50-R*((1-q)-.345*q*(1-q));r=PRoof(m,2*A,2*B,y,R,hr=B,lift=lift,out=.26,pal=True,p=p)
    if m.lod:r.lay1()
    else:r.lay();r.eave();raft(r,min(ov+1.0,B-.25),.060,(PAINT,GRN));fly(r)
    r.deck(-.135,(PAINT,'#357a64'));r.ledge(.50,.10,.07,(PAINT,RED),-.125,seg=.6);r.ledge(.10,.10,.06,(PAINT,RED),-.045,seg=.6);r.ledge(.08,.05,.05,(CLAY,'#9a9a9a'),.0,seg=.6);hips(r,B*.96,w=.22,hh=hh,figs=figs);fin(m,r.S(0,0,0),.85);return r
class NRoof(Roof): # roof over a many-sided plan
    def __init__(s,m,n,Ao,Ai,ye,R,lift,p=.30,rot=0,out=.16):s.m=m;s.n=n;s.Ao=Ao;s.Ai=Ai;s.ye=ye;s.R=R;s.lift=lift;s.p=p;s.rot=rot;s.pal=True;s.out=out;s.CV,s.UN=proto(cover),proto(under);s.tn=math.tan(PI/n);s.T=Ao-Ai
    def Q(s,k,u,t):
        u,t=np.broadcast_arrays(np.asarray(u,float),np.asarray(t,float));a=s.rot+k*2*PI/s.n;A=s.Ao-t;q=A/s.Ao;hw=np.maximum(A*s.tn,.04);x=np.minimum(1,np.abs(u)/hw);y=s.ye+s.R*((1-q)-.345*q*(1-q))+s.lift*x**3.2*np.maximum(0,1-t/(.9*s.Ao))**2.4;f=1+s.out/s.Ao*x**4*np.maximum(0,1-t/(.6*s.Ao))**3;A=A*f;u=u*f;return np.stack([A*math.sin(a)+u*math.cos(a),y,A*math.cos(a)-u*math.sin(a)],-1)
    def paths(s):
        o=[];W=s.Ao*s.tn;n=int(round(2*W/s.p));cs=-W+(np.arange(n+1))*2*W/n
        def f(c,k):
            t=min(s.T,s.Ao-abs(c)/s.tn)
            return None if t<.12 else s.Q(k,c,np.linspace(0,t,16))
        return [(cs,lambda c,k=k:f(c,k)) for k in range(s.n)]
    def face(s,dy,mat):
        for k in range(s.n):
            u=np.linspace(-1,1,9)[:,None];t=np.linspace(0,s.T,6)[None];P=s.Q(k,u*(s.Ao-t)*s.tn,t);P[...,1]+=dy;n=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]);s.m.grid(P,np.stack([u*(s.Ao-t)*s.tn,t+0*u],-1)/SC[mat[0]],mat,flip=n[1]>0)
    def edge(s,off,w,h,mat,dy):
        for k in range(s.n):W=(s.Ao-off)*s.tn;P=s.Q(k,np.linspace(-W,W,9),off);s.rail(P+np.array([0,dy,0]),w,h,mat)
    def rafts(s,tin,step=.32,rad=.055):
        for k in range(s.n):
            W=s.Ao*s.tn;n=int(2*W/step);
            for i in range(1,n):
                c=-W+2*W*i/n;tm=min(tin,s.Ao-abs(c)/s.tn-.05)
                if tm>.75:P=s.Q(k,c,np.array([.55,tm]));P[:,1]-=.20;s.m.tube(P,rad,(PAINT,GRN),n=8,seg=1.3)
                tm=min(1.05,s.Ao-abs(c)/s.tn-.03)
                if tm>.3:P=s.Q(k,c,np.array([.10,tm]));P[:,1]-=.105;s.m.beam(P[1],P[0],.07,.085,(PAINT,GRN),bv=0,seg=2)
    def ribs(s,w=.20,h=.18,t1=None):
        t=np.linspace(t1 or s.T,.35,12)
        for k in range(s.n):
            P=s.Q(k,(s.Ao-t)*s.tn,t);s.rail(P+np.array([0,h,0]),w,h+.12,(LIME,'#f1ecdf'));s.rail(P+np.array([0,h+.03,0]),w+.06,.03,(CLAY,'#d8d8d8'))
            if not s.m.lod:s.capline(P[::-1],h+.03)
            s.mangwa(P[-1]+np.array([0,.02,0]),P[-1]-P[-2],.36,.27)
    def all(s,tin):
        if s.m.lod:s.lay1()
        else:s.lay();s.eave();s.rafts(tin)
        s.face(-.13,(PAINT,'#357a64'));s.edge(.45,.09,.06,(PAINT,RED),-.12);s.edge(.09,.09,.06,(PAINT,RED),-.045);s.edge(.07,.05,.05,(CLAY,'#9a9a9a'),0);s.ribs()
def clip(m,k0,i0,ok): # keep only the parts of a roof on its own side of the valleys
    off=[0]
    for p in m.p:off.append(off[-1]+len(p))
    for k in range(k0,len(m.p)):t=m.t[k]-off[k];c=m.p[k][t].mean(1);m.t[k]=m.t[k][ok(c[:,0],c[:,2])]
    for i in range(i0,len(m.inst)):
        nm,ar,M,o,cc=m.inst[i];s=ok(o[:,0],o[:,2]);m.inst[i]=(nm,ar,M[s],o[s],cc[s])
    m.inst=[x for j,x in enumerate(m.inst) if j<i0 or len(x[2])]
def pads(m,P,t,b,r): # posts standing on squared stones below a raised floor
    for x,z in P:
        if b-t>.06:m.box(x-r*1.5,t-.1,z-r*1.5,x+r*1.5,t+min(.18,(b-t)*.6),z+r*1.5,(GRAN,'#e8e2d6'),.02,.5)
        m.solid(x-r,z-r,x+r,z+r,-1,b+2.6)
def frame_(m,S,b,h=.24):
    for a,E,off in S:m.push(0,0,0,a);m.box(E[0]-.10,b-h-.02,off-.09,E[-1]+.10,b-.03,off+.09,(PAINT,REDD),.012,.8,ax=0);m.pop()
# ---- one-storey garden pavilions
def pav(lod,seed,X,Z,t=.35,b=.75,hc=2.55,r=.13,st=lambda s,i:None,roof_='hip',out=.75,ov=1.15,hr=None,slope=.66,lift=.42,figs=3,big=.7,sign=None,sh=.42,steps=(('F',0,1.4),),rooms=(),boards=None,inner=(),cl=(),furn=None,skz=.45,tr=.40,ceil=True,ground=True,signoff=.44,m=None,wet=None,lg=False): # lg: rooms stay open where the leaves are lifted
    m=m or Mesh(seed,lod);rg=m.rg;X=np.array(X,float);Z=np.array(Z,float);w,d=X[-1]-X[0],Z[-1]-Z[0];px,pz=w/2+out,d/2+out;yc=b+hc;hb=.36;yt=yc-hb
    if ground:
        tier(m,-px,px,-pz,pz,t,0,rg,cap=min(.18,t*.6));slabs(m,-px+.36,-pz+.36,px-.36,pz-.36,t,rg,.7,holes=((-w/2+.15,-d/2+.15,w/2-.15,d/2-.15),) if b-t<.1 and boards!=[] else ())
        for sd,q,ws in steps:
            m.push(0,0,0,YAW[sd]);o=pz if sd in'FB' else px;e=d/2 if sd in'FB' else w/2
            m.push(q,0,o);stairs(m,ws,t,0,rg,n=max(2,round(t/.19)),cheek=t>.5);m.pop()
            if b-t>.28:m.box(q-ws*.36,t-.05,e+.10,q+ws*.36,t+(b-t)*.5,e+.52,(GRAN,'#dcd4c8'),.03,.6);m.floor(q-ws*.36,e-.1,q+ws*.36,e+.52,t+(b-t)*.5)
            m.pop()
    C=cols_(X,Z)+list(cl);S=sides(X,Z,w,d);pads(m,[q for q in C if not(wet and wet(*q))],t,b,r);[m.solid(x-r,z-r,x+r,z+r,-1,b+2.6) for x,z in C if wet and wet(x,z)]
    for x,z in C:
        if wet and wet(x,z):m.lathe([(0,b-.26),(r*1.35,b-.26),(r*1.55,b-.30),(r*1.7,.0),(r*2.1,-1.7)],(GRAN,'#e0d8cc'),8,x,0,z);column(m,x,z,b-.28,yc,r,base=False,head=1);continue
        column(m,x,z,t+min(.18,(b-t)*.6) if b-t>.06 else b,yc,r,base=b-t<=.06,head=1)
    headbeams(m,S,yc,r,hb)
    if b-t>.1:frame_(m,S,b)
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            q=st('FBRL'[sd],i);p=(E[i]+r*.8,E[i+1]-r*.8)
            if q=='lift':lifted(m,p,(b,yt),rg,z=off,tr=tr,hz=.5,hy=.8)
            elif q=='rail':nangan(m,(p[0],off),(p[1],off),b,.52)
            elif q:fill(m,p,(b,yt),rg=rg,z=off,**{'tr':tr,**q})
        m.pop()
    yax=ik(m,S,yc)
    if roof_=='pyr':pyr(m,w,d,yax,ov,slope,lift,figs)
    elif roof_=='gab':gable(m,w,d,yax,ov*.85,.75,slope=.62)
    else:roof(m,w,d,0,yax,ov=ov,hr=hr or min((d/2+ov)*.72,3.2),lift=lift,figs=figs,slope=slope,big=big)
    m.floor(X[0],Z[0],X[-1],Z[-1],b)
    if sign:board_(m,sign,sh,yc+.16+sh*.3,d/2+signoff,.22)
    if lod:
        m.quad([X[0],b,Z[-1]],[X[-1],b,Z[-1]],[X[-1],b,Z[0]],[X[0],b,Z[0]],(PLANK,'#8a6a48'),seg=4);m.quad([X[0],yc,Z[0]],[X[-1],yc,Z[0]],[X[-1],yc,Z[-1]],[X[0],yc,Z[-1]],(PAINT,'#2a4a3c'),seg=4)
        for k,q,a,c,o in inner:m.quad(*([[q,b,c],[q,b,a],[q,yc,a],[q,yc,c]] if k=='x' else [[a,b,q],[c,b,q],[c,yc,q],[a,yc,q]]),(HANJI,'#d8ccb0'),seg=3)
        return m
    for q in(boards if boards is not None else [(X[0]+.08,Z[0]+.08,X[-1]-.08,Z[-1]-.08)]):umaru(m,*q,b+.005)
    if ceil:coffers(m,X[0]+.12,Z[0]+.12,X[-1]-.12,Z[-1]-.12,yc+.12,.52)
    for k,q,a,c,o in inner:
        if k=='x':alongz(m,q);door_(m,a+r*.8,c-r*.8,b,yt,rg,open_=o,inz=1 if any(abs(R[1]-q)<.3 for R in rooms) else -1);m.pop()
        else:door_(m,a+r*.8,c-r*.8,b,yt,rg,z=q,open_=o)
        beam_=beamz if k=='x' else beamx;beam_(m,a+.1,c-.1,yc-.26,q,.34,.22,'beam2')
    e=.11
    for x0,x1,z0,z1 in rooms:
        g=dict(n=[],s=[],e=[],w=[])
        for sd,E,off,ed,nm in(('F',X,Z[-1],z1,'s'),('B',X,Z[0],z0,'n'),('R',Z,X[-1],x1,'e'),('L',Z,X[0],x0,'w')):
            if abs(off-ed)>.01:continue
            lo,hi=(x0,x1) if sd in'FB' else (z0,z1)
            for i in range(len(E)-1):
                k=i if sd in'FL' else len(E)-2-i;q=st(sd,k)
                if lg and q=='lift' and E[i]>lo-.01 and E[i+1]<hi+.01:g[nm].append((E[i]+.12,E[i+1]-.12,b,yt))
                if E[i]<lo-.01 or E[i+1]>hi+.01 or not isinstance(q,dict):continue
                if q['style'] in('door','win'):g[nm].append((E[i]+.30,E[i+1]-.30,b+(.95 if q['style']=='win' else 0),yt))
        for k,q,a,c,o in inner:
            if k=='x' and a>=z0-.01 and c<=z1+.01:
                if abs(q-x0)<.01:g['w'].append((a+.30,c-.30,b,yt))
                if abs(q-x1)<.01:g['e'].append((a+.30,c-.30,b,yt))
            if k=='z' and a>=x0-.01 and c<=x1+.01:
                if abs(q-z0)<.01:g['n'].append((a+.30,c-.30,b,yt))
                if abs(q-z1)<.01:g['s'].append((a+.30,c-.30,b,yt))
        skin(m,x0+e,x1-e,z0+e,z1-e,b,yt-b-.02,g)
    if furn:furn(m,X,Z,b)
    return m
D_=dict(style='door',kind='band',low=.42);W_=dict(style='win',kind='band');DO=dict(D_,open_=1);V_=dict(style='wall')

# ---- Juhamnu: the library below, the open hall above
def juh(lod):
    m=Mesh(101,lod);rg=m.rg;X=np.array([-7.2,-5.55,-1.95,1.95,5.55,7.2]);Z=np.array([-5.1,-3.6,0,3.6,5.1]);w,d=14.4,10.2;b=1.05;hc=3.0;r=.21;yc=b+hc;yt=yc-.42;y2=yc+.42;h2=2.75;y3=y2+h2;px,pz=w/2+1.5,d/2+1.5;o=.42
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for q in(-3.75,0,3.75):m.push(q,0,pz);stairs(m,1.9,b,0,rg);m.pop()
    for s in(1,-1):m.push(s*px,0,2.2,s*PI/2);stairs(m,1.6,b,0,rg);m.pop()
    m.push(0,0,-pz,PI);stairs(m,2.,b,0,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    Xi,Zi=X[1:5],Z[1:4];S=sides(X,Z,w,d);Si=sides(Xi,Zi,11.1,7.2);CO,CI=cols_(X,Z),cols_(Xi,Zi)
    for x,z in CO+CI:column(m,x,z,b,yc,r if (x,z) in CO else r*.95,base=(x,z) in CO,head=1);m.solid(x-r,z-r,x+r,z+r,b-1,b+3)
    headbeams(m,S,yc,r);headbeams(m,Si,yc,r);m.floor(-w/2,-d/2,w/2,d/2,b)
    ge={'F':(1,2,3),'B':(2,),'R':(1,),'L':(1,)} # railing left open here
    for sd,(a,E,off) in zip('FBRL',S):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            k=i if sd in'FL' else len(E)-2-i
            if k not in ge[sd]:nangan(m,(E[i]+r*.8,off),(E[i+1]-r*.8,off),b,.55)
        m.pop()
    for sd,(a,E,off) in zip('FBRL',Si):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            q=(E[i]+r*.8,E[i+1]-r*.8)
            if sd in'FB' and i==1:lifted(m,q,(b,yt),rg,z=off,tr=.5)
            else:fill(m,q,(b,yt),'door' if sd=='F' else 'win',rg,z=off,kind='band',tr=.5,low=.42)
        m.pop()
    # floor of the upper storey with its balcony, and the carved arms below it
    for a,L,q in((0,w/2,d/2),(PI,w/2,d/2),(PI/2,d/2,w/2),(-PI/2,d/2,w/2)):
        m.push(0,0,0,a);m.box(-L-o,y2-.30,q+o-.14,L+o,y2-.04,q+o,(PAINT,GRN),.012,.8,ax=0);m.box(-L-.15,yc,q-.14,L+.15,y2-.05,q+.14,(PAINT,REDD),.012,.8,ax=0);m.quad([-L-o,y2-.05,q],[L+o,y2-.05,q],[L+o,y2-.05,q+o],[-L-o,y2-.05,q+o],(PLANK,'#8a6a4a'),seg=1.6)
        for e_ in(X if a in(0,PI) else Z):
            e_=e_ if a in(0,-PI/2) else -e_;m.box(e_-.09,y2-.34,q,e_+.09,y2-.05,q+o-.1,(PAINT,GRN),.01,.8,ax=2)
            if not lod:m.push(e_,yc-.22,q,-PI/2);artpoly(m,WING*[.8,.9],.11,'wing',b=0);m.pop()
        m.pop()
    hol=(-7.08,-2.75,-5.70,1.55);R_=(PAINT,REDD)
    umaru(m,-w/2-o,d/2+.1,w/2+o,d/2+o,y2);umaru(m,-w/2-o,-d/2-o,w/2+o,-d/2-.1,y2);umaru(m,-w/2-o,-d/2-.1,-w/2-.1,d/2+.1,y2,1);umaru(m,w/2+.1,-d/2-.1,w/2+o,d/2+.1,y2,1)
    for q in((-w/2-.12,hol[3],w/2+.12,d/2+.12),(-w/2-.12,-d/2-.12,w/2+.12,hol[1]),(hol[2],hol[1],w/2+.12,hol[3])):m.floor(*q,y2)
    B=[(-w/2-o+.08,d/2+o-.08),(w/2+o-.08,d/2+o-.08),(w/2+o-.08,-d/2-o+.08),(-w/2-o+.08,-d/2-o+.08)]
    for i in range(4):nangan(m,B[i],B[(i+1)%4],y2,.66)
    rr=.18
    for x,z in CO+CI:column(m,x,z,y2-.05,y3,rr,base=False,head=1);m.solid(x-rr,z-rr,x+rr,z+rr,y2,y2+3)
    headbeams(m,S,y3,rr,.36);headbeams(m,Si,y3,rr,.36)
    for sd,(a,E,off) in zip('FBRL',Si):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            q=(E[i]+rr*.8,E[i+1]-rr*.8)
            if sd=='F' or i==1:lifted(m,q,(y2,y3-.36),rg,z=off,tr=.40)
            else:fill(m,q,(y2,y3-.36),'door',rg,z=off,kind='band',tr=.40,low=.42)
        m.pop()
    yax=ik(m,S,y3);roof(m,w,d,0,yax,ov=1.85,hr=3.5,lift=.66,figs=5,slope=.70,big=1.05);board_(m,'s:宙合樓',.85,y3+.34,d/2+.48,.22);board_(m,'s:奎章閣',.62,yc-.10,d/2+.30,.10)
    if lod:
        Q=lambda x,z,y,c,f=1:m.quad(*[[p*x,y,q*z] for p,q in(((-1,1),(1,1),(1,-1),(-1,-1)) if f else ((-1,-1),(1,-1),(1,1),(-1,1)))],c,seg=4)
        Q(w/2,d/2,b,(PLANK,'#8a6a48'));Q(w/2,d/2,y3,(PAINT,'#2a4a3c'),0);Q(w/2,d/2,y2-.02,(PLANK,'#a98a68'));Q(w/2,d/2,yc+.02,(PAINT,'#2a4a3c'),0);return m
    e=.13;H=hc-.42;gw=lambda a,c:(a+.33,c-.33)
    umaru(m,-w/2+.1,3.62,w/2-.1,d/2-.1,b+.006);umaru(m,-w/2+.1,-d/2+.1,w/2-.1,-3.62,b+.006);umaru(m,-w/2+.1,-3.6,-5.57,3.6,b+.006,1);umaru(m,5.57,-3.6,w/2-.1,3.6,b+.006,1);umaru(m,-1.93,-3.58,1.93,3.58,b+.006)
    for s in(1,-1): # a heated room on each side of the boarded hall
        for j,(p,q) in enumerate(((-3.6,0),(0,3.6))):alongz(m,s*1.95);door_(m,p+r*.8,q-r*.8,b,yt,rg,open_=j,inz=-s);m.pop()
        x0,x1=sorted((s*1.95,s*5.55));sg=[(*gw(-3.6,0),b,yt),(*gw(0,3.6),b,yt)];wn=[(p,q,b+.95,yt) for p,q,_,_ in sg]
        skin(m,x0+e,x1-e,-3.6+e,3.6-e,b,H-.02,{'s':[(*gw(x0,x1),b,yt)],'n':[(*gw(x0,x1),b+.95,yt)],'e':sg if s<0 else wn,'w':wn if s<0 else sg})
        k=b+.013;[bookrack(m,s*2.75+s*i*1.55,-3.05,k,0,1.45,1.95,5) for i in range(2)];[bookrack(m,s*5.12,z,k,-s*PI/2,1.5,1.35,3) for z in(-1.5,.9)];sdesk(m,s*3.5,.4,k,s*PI/2 if 0 else PI);seat(m,s*3.5,-.45,k,0,'#355a48' if s>0 else '#2f4f78','#c8a04a',1.4,.75,False);Hs.lampstand(m,s*4.55,.4,k);sdesk(m,s*3.6,2.3,k,0)
    x=-w/2+.3 # joists and boards seen from below
    while x<w/2-.1:
        for a,c in(((-d/2,hol[1]),(hol[3],d/2)) if hol[0]-.05<x<hol[2]+.05 else ((-d/2,d/2),)):m.box(x-.05,y2-.20,a+.1,x+.05,y2-.045,c-.1,(PLANK,'#a07a54'),.004,1.4,ax=2)
        x+=.45
    for a,c,p,q in((hol[2],w/2,-d/2,d/2),(-w/2,hol[2],hol[3],d/2),(-w/2,hol[2],-d/2,hol[1])):m.quad([a,y2-.046,p],[c,y2-.046,p],[c,y2-.046,q],[a,y2-.046,q],(PLANK,'#a07a54'),seg=1.5)
    for s in(1,-1):beamz(m,-3.4,3.4,yc-.02,s*1.95,.38,.26)
    y=b+.006;pscreen(m,0,-3.0,y,['cha%d'%(i%4) for i in range(6)],.46,1.75);seat(m,0,-2.25,y,0,'#9a2c2c','#d8b04a',1.8,.95);sdesk(m,0,-1.4,y,PI);mats(m,[(s*1.1,z) for s in(1,-1) for z in(.3,1.2)],y)
    n=16;Rr=(y2-b)/n;L=hol[3]-hol[1];run=(L-.12)/(n-1);xc=(hol[0]+hol[2])/2;ws=.96 # stair in the west gallery, climbing north
    for i in range(n-1):
        za=hol[3]-.04-(i+1)*run;yy=b+(i+1)*Rr;m.box(xc-ws/2,yy-.045,za-.03,xc+ws/2,yy,za+run,(PLANK,'#b08a62'),.006,.5,ax=0);m.box(xc-ws/2,yy-Rr,za+run-.03,xc+ws/2,yy-.04,za+run-.01,(PLANK,'#8a6a4a'),0,.6);m.floor(xc-ws/2,za-(.02 if i<n-2 else .14),xc+ws/2,za+run,yy)
    for s in(1,-1):
        x=xc+s*(ws/2+.04);m.beam([x,b+.05,hol[3]+.02],[x,y2-.05,hol[1]+.02],.07,.30,R_,bv=.008);m.beam([x,b+1.,hol[3]-.05],[x,y2+.85,hol[1]+.02],.05,.06,R_,bv=.008);m.box(x-.03,b,hol[3]-.08,x+.03,b+1.02,hol[3],R_,.006,.8)
        for i in range(n-1):yy=b+(i+1)*Rr;za=hol[3]-.04-(i+1)*run;m.solid(x-.03,za,x+.03,za+run,yy-.5,yy+1.)
    nangan(m,(hol[2]+.03,hol[1]+.9),(hol[2]+.03,hol[3]+.03),y2,.7);nangan(m,(hol[2]+.03,hol[3]+.03),(hol[0]-.05,hol[3]+.03),y2,.7)
    umaru(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,y2+.003,hole=hol,cols=10)
    for x in(-1.95,1.95):beamz(m,-3.4,3.4,y3-.06,x,.42,.30)
    coffers(m,-w/2+.12,-d/2+.12,w/2-.12,d/2-.12,y3+.42,.66)
    y=y2+.004;pscreen(m,0,-3.0,y,['ink%d'%(i%4) for i in range(8)],.46,1.65);seat(m,0,-2.2,y,0,'#9a2c34','#d8b04a',1.9,1.);sdesk(m,0,-1.3,y,PI);mats(m,[(s*q,z) for s in(1,-1) for q in(1.3,2.5) for z in(.2,1.1)],y)
    for s in(1,-1):candle(m,s*1.6,-2.2,y,1.2);candle(m,s*4.6,2.4,y,1.2);sdesk(m,s*3.9,1.9,y,s*-PI/2);[bookrack(m,s*(3.2+i*1.5),-3.1,y,0,1.4,1.6,4) for i in range(2)]
    return m
def f_scroll(m,x,z,y,a): # scrolls and chests laid out for airing
    m.push(x,y,z,a);w=(FINE,'#6a3420');m.box(-.95,.42,-.34,.95,.46,.34,w,.008,.4,ax=0);[m.box(s*.86-.02,0,t*.28-.02,s*.86+.02,.42,t*.28+.02,w,.004) for s in(1,-1) for t in(1,-1)];rg=m.rg
    for i in range(7):q=-.78+i*.26;m.tube([[q,.505,-.28],[q,.505,.28]],.042,(HANJI,'#efe4c8'),12);[m.tube([[q,.505,t*.28],[q,.505,t*.33]],.016,(FINE,'#3a1c12'),8) for t in(1,-1)];m.box(q-.044,.47,-.03,q+.044,.552,.03,(CLOTH,['#8c2c34','#2f4a78','#355a48'][i%3]),.01)
    m.solid(-1,-.36,1,.36,-.2,.6);m.pop()
def chest(m,x,z,y,a=0,c='#7a2418'):
    m.push(x,y,z,a);w=(FINE,c);g=(BRONZE,'#c8a24e');m.box(-.52,.10,-.30,.52,.62,.30,w,.012,.5,ax=0);m.box(-.54,.62,-.32,.54,.70,.32,w,.014,.5,ax=0);m.box(-.50,.0,-.27,.50,.10,.27,(FINE,'#4a1c12'),.01);m.box(-.09,.46,.30,.09,.66,.312,g,.004)
    for s in(1,-1):m.box(s*.44-.05,.14,.30,s*.44+.05,.62,.308,g,.003);m.box(s*.52-.0,.30,-.08,s*.52+s*.03,.36,.08,g,.004) if s>0 else m.box(-.55,.30,-.08,-.52,.36,.08,g,.004)
    m.solid(-.55,-.33,.55,.33,-.2,.8);m.pop()
def f_seo(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;[f_scroll(m,(X[2]+X[5])/2+q,z,y,0) for q in(-2.6,0,2.6) for z in(-.8,.7)];k=b+.013
    for a,c in((xl,X[2]),(X[5],xr)):n=int((c-a-.4)//1.25);[chest(m,a+.8+i*1.25,zb+.55,k,0,['#7a2418','#2c2420','#5a3018'][i%3]) for i in range(n)];bookrack(m,c-.42 if a==xl else a+.42,.4,k,-PI/2 if a==xl else PI/2,1.6,1.7);sdesk(m,(a+c)/2,.7,k,0);Hs.lampstand(m,(a+c)/2+1.,.7,k)
# ---- Buyongjeong: a cross-shaped pavilion with its north arm over the pond
def buy(lod):
    m=Mesh(103,lod);rg=m.rg;h,L=1.72,3.85;t=.32;b=.92;hc=2.55;r=.125;yc=b+hc;yt=yc-.34;zp=-1.35 # the pond begins at zp
    tier(m,-L-1.0,L+1.0,zp,L+1.0,t,0,rg,skip='b');slabs(m,-L-.62,zp,L+.62,L+.62,t,rg,.7)
    if not lod:st2(m,-L-1.02,L+1.02,-1.7,-.1,0,rg) if 0 else None
    m.push(0,0,L+1.0);stairs(m,1.8,t,0,rg,n=2,cheek=False);m.pop();o=.52
    m.box(-.75,t-.05,L+o+.04,.75,t+.30,L+o+.42,(GRAN,'#dcd4c8'),.03,.6);m.floor(-.75,L+o-.1,.75,L+o+.42,t+.30)
    C=[(s*a,q*c) for a,c in((h,L),(L,h),(h,h)) for s in(1,-1) for q in(1,-1)]
    for x,z in C:
        wet=z<zp;y0=-1.7 if wet else t
        if wet:n=6;a=np.arange(6)*PI/3+PI/6;m.push(x,0,z,0,-PI/2);m.poly(np.c_[np.cos(a),np.sin(a)]*.21,0.001,(GRAN,GR),0) if 0 else None;m.pop();m.lathe([(0,b-.30),(.17,b-.30),(.19,b-.34),(.21,.0),(.25,-1.7)],(GRAN,'#e0d8cc'),6,x,0,z)
        else:m.box(x-.19,t-.1,z-.19,x+.19,t+.26,z+.19,(GRAN,'#e8e2d6'),.02,.5)
        column(m,x,z,b-.32 if wet else t+.24,yc,r,base=False,head=1);m.solid(x-r,z-r,x+r,z+r,-1,b+2.6)
    S=[(a,np.array([-h,h]),L) for a in(0,PI,PI/2,-PI/2)]+[(a,np.array(E),h) for a in(0,PI,PI/2,-PI/2) for E in([h,L],[-L,-h])];headbeams(m,S,yc,r,.34);frame_(m,S,b)
    # veranda outline and railing
    q=h+o;Lq=L+o;V=[(-q,-Lq),(q,-Lq),(q,-q),(Lq,-q),(Lq,q),(q,q),(q,Lq),(-q,Lq),(-q,q),(-Lq,q),(-Lq,-q),(-q,-q)]
    for i in range(12):
        a,c=V[(i+1)%12],V[i];dx,dz=np.sign(c[0]-a[0]),np.sign(c[1]-a[1]);ins=.07;a_=np.array(a,float);c_=np.array(c,float)
        nn=np.array([dz*-1,dx]) # outward
        if i==6:nangan(m,tuple(a_-nn*ins),(-.8,a[1]-nn[1]*ins),b,.52);nangan(m,(.8,a[1]-nn[1]*ins),tuple(c_-nn*ins),b,.52)
        else:nangan(m,tuple(a_-nn*ins),tuple(c_-nn*ins),b,.52)
        lo,hi=np.minimum(a_,c_)-(.05,.05),np.maximum(a_,c_)+(.05,.05);e=.052 if dx==0 else -.004;lo[1]+=e*(dx==0);hi[1]-=e*(dx==0);m.box(lo[0],b-.24,lo[1],hi[0],b-.03,hi[1],(PAINT,GRN),.01,.8)
    for x0,z0,x1,z1 in((-q,-Lq,q,Lq),(-Lq,-q,-q,q),(q,-q,Lq,q)):
        m.floor(x0,z0,x1,z1,b);m.quad([x0,b-.04,z0],[x1,b-.04,z0],[x1,b-.04,z1],[x0,b-.04,z1],(PLANK,'#8a6a4a'),seg=1.5)
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,0,a);p=(E[0]+r*.8,E[1]-r*.8);lifted(m,p,(b,yt),rg,z=off,kind='sq' if sd in(1,) else 'band',tr=.40,hz=.5,hy=.9);m.pop()
    yax=ik(m,S,yc)
    for a in(0,PI/2):
        k0,i0=len(m.p),len(m.inst);m.push(0,0,0,a);roof(m,2*L,2*h,0,yax,ov=1.38,hr=1.85,lift=.46,figs=3,slope=.70,big=.72,p=.29);m.pop();g=.10
        clip(m,k0,i0,(lambda x,z:np.abs(x)>np.abs(z)-g) if a==0 else (lambda x,z:np.abs(z)>np.abs(x)-g))
    B_=h+1.38 # valley gutters
    R=B_*.70;qq=h/B_;y_=yax+.50-R*((1-qq)-.345*qq*(1-qq))
    for sx in(1,-1):
        for sz in(1,-1):
            u=np.linspace(.25,B_-.05,9);qv=u/B_;yv=y_+R*((1-qv)-.345*qv*(1-qv));P=np.stack([sx*u,yv+.05,sz*u],-1);PRoof.rail(type('o',(),dict(m=m))(),P,.34,.05,(CLAY,'#a8a8a8'))
    board_(m,'s:芙蓉亭',.40,yc+.22,L+.42,.22);m.push(0,0,0,PI/2);board_(m,'s:芙蓉亭',.40,yc+.22,L+.42,.22) if 0 else None;m.pop()
    if lod:
        for x0,z0,x1,z1 in((-h,-L,h,L),(-L,-h,L,h)):m.quad([x0,b,z1],[x1,b,z1],[x1,b,z0],[x0,b,z0],(PLANK,'#8a6a48'),seg=4);m.quad([x0,yc+.01,z0],[x1,yc+.01,z0],[x1,yc+.01,z1],[x0,yc+.01,z1],(PAINT,'#2a4a3c'),seg=4)
        return m
    umaru(m,-q,-Lq,q,Lq,b+.005,4);umaru(m,-Lq,-q,-q-.01,q,b+.005,2);umaru(m,q+.01,-q,Lq,q,b+.005,2)
    coffers(m,-h+.1,-L+.1,h-.1,L-.1,yc+.13,.54);coffers(m,-L+.1,-h+.1,-h-.1,h-.1,yc+.13,.54);coffers(m,h+.1,-h+.1,L-.1,h-.1,yc+.13,.54)
    m.box(-h+.1,b,-L+.1,h-.1,b+.10,-h-.15,(PLANK,'#c49a68'),.012,.6,ax=0);m.floor(-h+.1,-L+.1,h-.1,-h-.15,b+.10) # the king's place stands a little higher
    y=b+.105;seat(m,0,-2.7,y,PI,'#9a2c34','#d8b04a',1.5,.8,False);sdesk(m,1.05,-2.6,y,-PI/2);mats(m,[(s*2.7,z) for s in(1,-1) for z in(-.7,.6)]+[(0,2.4)],b+.006);Hs.soban(m,0,.1,b+.006,.2);Hs.soban(m,-1.1,-2.4,y,.4);candle(m,-1.2,2.9,b,1.05);candle(m,1.2,2.9,b,1.05);return m
# ---- Jondeokjeong: six-sided, one roof above the other
def hexfloor(m,R,y,t0=None): # boards in a hexagon whose flat side looks to +z
    A=R*math.cos(PI/6);n=int(2*A/.165);zz=np.linspace(-A,A,n+1);rg=m.rg;hw=lambda z:R-abs(z)/math.tan(PI/3)
    for a,c in zip(zz[:-1],zz[1:]):
        w=min(hw(a),hw(c));m.box(-w,y-.045,a+.002,w,y+rg.normal(-.001,.0007),c-.002,(PLANK,lin('#e0b47e')*rg.uniform(.82,1.1)),.003,1.2,ax=0,skip='y-')
    k=8;zz=np.linspace(-A,A,k+1);[m.floor(-max(hw(a),hw(c))+.05,a,max(hw(a),hw(c))-.05,c,y) for a,c in zip(zz[:-1],zz[1:])]
def jon(lod):
    m=Mesh(104,lod);rg=m.rg;Ri,Ro=2.0,2.95;c3=math.cos(PI/6);t=.40;b=.86;yc1=b+2.15;yc2=b+3.75;S=lambda R:[(k*PI/3,np.array([-R/2,R/2]),R*c3) for k in range(6)];rm=PI/6
    Rb=Ro+.62
    for k in range(6): # six-sided base
        m.push(0,0,0,k*PI/3);L=Rb/2
        if lod:m.box(-L,-1.8,Rb*c3-.4,L,t,Rb*c3,(GRAN,GR),0,3)
        else:st2(m,-L,L,t-.2,t,Rb*c3+.03,rg,big=True);st2(m,-L,L,-.3,t-.2,Rb*c3,rg);st2(m,-L,L,-1.8,-.3,Rb*c3+.02,rg,big=True)
        m.pop()
    a=np.arange(6)*PI/3;m.push(0,t-.02,0,0,-PI/2);m.poly(np.c_[np.cos(a),np.sin(a)]*(Rb-.40),.05,(GRAN,'#d8d0c4'),0);m.pop()
    kz=6;zz=np.linspace(-Rb*c3,Rb*c3,kz+1);[m.floor(-(Rb-min(abs(p),abs(q))/math.tan(PI/3)),p,Rb-min(abs(p),abs(q))/math.tan(PI/3),q,t) for p,q in zip(zz[:-1],zz[1:])]
    for z_,a_ in((Rb*c3,0),(-Rb*c3,PI)):
        if a_==0:m.push(0,0,z_);stairs(m,1.5,t,0,rg,n=2,cheek=False);m.pop()
    m.box(-.6,t-.05,Ro*c3+.08,.6,t+.24,Ro*c3+.46,(GRAN,'#dcd4c8'),.03,.6);m.floor(-.6,Ro*c3-.1,.6,Ro*c3+.46,t+.24)
    ang=[rm+k*PI/3 for k in range(6)]
    for q in ang: # inner columns, and three slender posts at every outer corner
        x,z=Ri*math.sin(q),Ri*math.cos(q);m.box(x-.2,t-.1,z-.2,x+.2,t+.2,z+.2,(GRAN,'#e8e2d6'),.02,.5);column(m,x,z,t+.18,yc2,.135,base=False,head=1);m.solid(x-.14,z-.14,x+.14,z+.14,-1,4)
        x,z=Ro*math.sin(q),Ro*math.cos(q)
        for dq in(0,1,-1):
            u=np.array([x,z]);
            if dq:n_=np.array([Ro*math.sin(q+dq*PI/3),Ro*math.cos(q+dq*PI/3)])-u;u=u+n_/np.linalg.norm(n_)*.40
            m.box(u[0]-.10,t-.1,u[1]-.10,u[0]+.10,t+.16,u[1]+.10,(GRAN,'#e8e2d6'),.012,.4);m.tube([[u[0],t+.14,u[1]],[u[0],yc1,u[1]]],[.064,.058],(PAINT,RED),12 if not lod else 6,seg=.8);m.solid(u[0]-.07,u[1]-.07,u[0]+.07,u[1]+.07,-1,4)
    headbeams(m,S(Ro),yc1,.06,.22);frame_(m,S(Ro),b);frame_(m,S(Ri),b+.13)
    for a,E,off in S(Ro):m.push(0,0,0,a);m.tube([[E[0],yc1+.13,off],[E[1],yc1+.13,off]],.10,(PAINT,GRN),10,seg=1.);m.pop()
    for k in range(6):
        m.push(0,0,0,k*PI/3);o=Ro*c3-.02
        if k:nangan(m,(-Ro/2+.45,o),(Ro/2-.45,o),b,.50)
        m.pop()
    Ao=Ro*c3+.82;Ai=Ri*c3+.10;R=.60*Ao;q=Ro*c3/Ao;ye=yc1+.13+.10+.24-R*((1-q)-.345*q*(1-q));r1=NRoof(m,6,Ao,Ai,ye,R,.26,p=.28);r1.all(Ao-Ai+.02);yt=ye+R*((1-Ai/Ao)-.345*Ai/Ao*(1-Ai/Ao))
    for a,E,off in S(Ri+.08):
        m.push(0,0,0,a);m.rg;m.box(E[0],yt-.16,off-.10,E[1],yt+.20,off+.20,(LIME,'#f1ecdf'),.01,.5,ax=0);m.box(E[0]-.02,yt+.20,off-.08,E[1]+.02,yt+.235,off+.24,(CLAY,'#d0d0d0'),.005,.5,ax=0);m.pop()
    headbeams(m,S(Ri),yc2,.135,.36);headbeams(m,S(Ri),yt-.10,.135,.24);yax=ik(m,S(Ri),yc2)
    for a,E,off in S(Ri): # latticed openings between the two roofs
        m.push(0,0,0,a);p,q=E[0]+.12,E[1]-.12;y0,y1=yt+.235,yc2-.36
        if y1-y0>.12 and not lod:lattice(m,p,y0,q,y1,off,'sq',(PAINT,GRN),p=.12)
        m.pop()
    Ao=Ri*c3+1.10;R=.72*Ao;q=Ri*c3/Ao;ye=yax+.10+.24-R*((1-q)-.345*q*(1-q));r2=NRoof(m,6,Ao,.02,ye,R,.34,p=.29);r2.all(1.5);fin(m,[0,ye+R,0],.95)
    board_(m,'s:尊德亭',.42,yc1-.36,Ro*c3+.10,.12)
    m.floor(-.1,-.1,.1,.1,b)
    if lod:
        a=ang;P=lambda R,y:np.array([[R*math.sin(q),y,R*math.cos(q)] for q in a]);tr=[[0,i,i+1] for i in range(1,5)]
        for R_,y,n,c in((Ro,b,1,(PLANK,'#8a6a48')),(Ri,yc2,-1,(PAINT,'#2c4a5a'))):m.add(P(R_,y),np.tile([0,n,0.],(6,1)),P(R_,y)[:,[0,2]],tr,c)
        return m
    hexfloor(m,Ro-.05,b+.004);hexfloor(m,Ri-.02,b+.14)
    yy=yc2+.30;P=np.array([[0,yy,0]]+[[(Ri+.02)*math.sin(q),yy,(Ri+.02)*math.cos(q)] for q in ang]);u0,v0,u1,v1=AR['dragon'];s=2*Ri*1.04;U=np.c_[u0+(u1-u0)*(P[:,0]/s+.5),v0+(v1-v0)*(P[:,2]/s+.5)];m.add(P,np.tile([0,-1.,0],(7,1)),U,[[0,i+1,(i+1)%6+1] for i in range(6)],(HART,'#ffffff'))
    for a,E,off in S(Ri):m.push(0,0,0,a);strip(m,E[0],E[1],yc2,yy,off-.13,'gild',1.0,-1);m.pop()
    z=-Ri*c3+.17;m.push(0,yc2-.72,z,0,.10);m.box(-1.02,-.34,-.05,1.02,.34,-.006,(PAINT,'#2f5a48'),.01);art(m,[-.98,-.29,0],[.98,-.29,0],[.98,.29,0],[-.98,.29,0],'jaseo',seg=9);m.pop()
    y=b+.145;seat(m,0,-.75,y,0,'#355a48','#c8a04a',1.3,.7,False);sdesk(m,0,.05,y,PI);return m

# ---- the smaller halls
sp=np.linspace
def f_yhd(m,X,Z,b):
    y=b+.006;pscreen(m,-1.95,-1.55,y,['ink%d'%(i%4) for i in range(6)],.42,1.5);seat(m,-1.95,-.85,y,0,'#9a2c34','#d8b04a',1.7,.9);sdesk(m,-1.95,-.05,y,PI);mats(m,[(-1.95+q,z) for q in(-1.2,1.2) for z in(.5,1.2)],y);k=b+.013;seat(m,2.9,-1.2,k,0,'#355a48','#c8a04a',1.4,.75,False);sdesk(m,2.9,-.4,k,PI);Hs.lampstand(m,4.2,-1.1,k)
def yhd(lod):
    X=[-4.9,-2.95,-1.,1.,2.95,4.9];Z=[-3.3,-1.9,1.9,3.3]
    def st(s,i):
        if s=='F':return None if i in(1,) else 'rail'
        if s=='B':return None if i==3 else 'rail'
        if s=='L':return 'lift' if i==1 else 'rail'
        return W_ if i==1 else 'rail'
    return pav(lod,110,X,Z,t=1.05,b=1.50,hc=2.75,r=.15,st=st,out=1.0,ov=1.35,hr=2.6,slope=.68,lift=.52,figs=0,big=.85,sign='s:暎花堂',sh=.62,steps=(('F',-1.98,1.7),('F',2.0,1.5),('B',-1.98,1.6)),cl=[(1.,-1.9),(1.,1.9),(2.95,-1.9),(2.95,1.9),(-1.,-1.9),(-1.,1.9),(-2.95,-1.9),(-2.95,1.9)],rooms=((1.,4.9,-1.9,1.9),),inner=(('x',1.,-1.9,1.9,1),('z',1.9,1.,2.95,1),('z',1.9,2.95,4.9,0),('z',-1.9,1.,2.95,0),('z',-1.9,2.95,4.9,0)),boards=[(-4.82,-3.22,.98,3.22),(1.02,-3.22,4.82,-1.94),(1.02,1.94,4.82,3.22)],furn=f_yhd)
def seo(lod):
    X=sp(-10.8,10.8,10);Z=[-3.3,1.7,3.3]
    def st(s,i):
        if s=='F':return None if i in(1,4,7) else 'rail'
        if s=='B':return 'lift' if i in(3,4,5) else (W_ if i%2 else V_)
        return V_ if i==(0 if s=='L' else 1) else None
    def furn(m,X,Z,b):
        k=b+.013;[f_scroll(m,q,z,b+.006,0) for q in(-2.4,0,2.4) for z in(-1.9,-.3)];f_scroll(m,-2.4,2.5,b+.006,0);f_scroll(m,2.4,2.5,b+.006,0)
        for a in(-10.8,3.6):[chest(m,a+.9+i*1.3,-2.75,k,0,['#7a2418','#2c2420','#5a3018'][i%3]) for i in range(5)];bookrack(m,a+(.42 if a<0 else 6.78),-.6,k,PI/2 if a<0 else -PI/2,1.6,1.7);sdesk(m,a+3.6,-.3,k,0);Hs.lampstand(m,a+4.6,-.3,k)
    I=[('x',-3.6,-3.3,1.7,1),('x',3.6,-3.3,1.7,1)]+[('z',1.7,X[i],X[i+1],int(i in(1,7))) for i in(0,1,2,6,7,8)]
    return pav(lod,111,X,Z,t=.62,b=1.05,hc=2.7,r=.14,st=st,out=.95,ov=1.3,hr=2.5,figs=0,big=.85,sign='s:書香閣',sh=.60,steps=(('F',0,1.8),('F',-7.2,1.4),('F',7.2,1.4)),cl=[(x,1.7) for x in X[1:-1]]+[(-3.6,-.8),(3.6,-.8)],rooms=((-10.8,-3.6,-3.3,1.7),(3.6,10.8,-3.3,1.7)),inner=I,boards=[(-3.58,-3.22,3.58,1.66),(-10.7,1.74,10.7,3.22)],furn=furn)
def f_small(x,z,a=0,c='#355a48',rack=None,mat=()):
    def f(m,X,Z,b):
        k=b+.013;seat(m,x,z,k,a,c,'#c8a04a',1.3,.7,False);sdesk(m,x+.8*math.sin(a),z+.8*math.cos(a),k,a+PI)
        if rack:bookrack(m,rack[0],rack[1],k,rack[2],1.3,1.5,4)
        mats(m,list(mat),b+.006) if mat else None
    return f
def hui(lod):return pav(lod,112,[-2.2,0,2.2],[-1.25,1.25],t=.38,b=.80,hc=2.35,st=lambda s,i:(DO if s=='F' and i==0 else W_ if s in'BL' and not(s=='B' and i==0) else None if s=='F' else 'rail') if not(s=='B' and i==0) else 'rail',figs=0,sign='s:喜雨亭',signoff=1.0,rooms=((-2.2,0,-1.25,1.25),),inner=(('x',0,-1.25,1.25,0),),boards=[(.02,-1.17,2.12,1.17)],steps=(('F',1.1,1.3),),furn=f_small(-1.1,-.6,rack=None,mat=[(1.1,.3)]))
def che(lod): # hall with a raised open wing at one end
    m=pav(lod,113,[-3.2,-1.1,1.1,3.2],[-1.6,1.6],t=.40,b=.82,hc=2.45,st=lambda s,i:(DO if i==1 else W_) if s=='F' and i<2 else (W_ if s in'BL' else None),figs=0,rooms=((-3.2,1.1,-1.6,1.6),),inner=(('x',1.1,-1.6,1.6,1),),boards=[(1.12,-1.52,3.12,1.52)],steps=(('F',0,1.3),),furn=f_small(-1.,-.9,rack=(-2.95,.2,PI/2)),big=.7)
    m.push(2.15,0,3.55);pav(lod,114,[-1.05,1.05],[-1.75,1.75],t=.40,b=1.10,hc=2.12,st=lambda s,i:None if s=='B' else 'rail',roof_='gab',ov=1.0,sign='s:千石亭',sh=.36,signoff=.80,steps=(),m=m);m.pop()
    if not lod:m.box(1.4,.82,1.7,2.9,.96,2.05,(PLANK,'#9a7048'),.01,.6);m.floor(1.2,1.5,3.1,2.0,.96)
    return m
def pye(lod):return pav(lod,115,[-3.1,-1.05,1.05,3.1],[-1.55,1.55],t=.45,b=.86,hc=2.4,st=lambda s,i:{'F':[DO,'lift',None],'B':[W_,'lift','rail'],'L':[W_],'R':['rail']}[s][i],figs=0,sign='s:砭愚榭',rooms=((-3.1,-1.05,-1.55,1.55),),inner=(('x',-1.05,-1.55,1.55,1),),boards=[(-1.03,-1.47,3.02,1.47)],steps=(('F',0,1.4),),furn=f_small(-2.1,-.85,rack=None,mat=[(0,.2),(1.9,-.2)]))
def turtle(m): # stone basin with a small stone turtle looking toward the pavilion
    m.box(-.95,-.2,-.70,.95,.34,.70,(GRAN,'#e0d8cc'),.04,.4) if m.lod else None
    if m.lod:return
    for a,L,o in((0,.95,.72),(PI,.95,.72),(PI/2,.53,.95),(-PI/2,.53,.95)):m.push(0,0,0,a);m.box(-L,-.3,o-.18,L,.36,o,(GRAN,'#e0d8cc'),.03,.3);m.pop()
    m.quad([-.8,.20,.6],[.8,.20,.6],[.8,.20,-.6],[-.8,.20,-.6],(GLAZE,'#22342c'));m.push(0,.36,.98);g=(GRAN,'#cfc6b8');m.lathe([(0,.24),(.12,.22),(.22,.13),(.26,.04),(.24,.0),(0,.0)],g,16);[m.tube([[s*.18,.03,q],[s*.30,.02,q*1.2]],[.055,.035],g,8) for s in(1,-1) for q in(.15,-.14)];m.tube([[0,.09,-.22],[0,.16,-.34],[0,.17,-.44]],[.06,.055,.04],g,8);m.pop();m.solid(-.95,-.75,.95,1.2,-.3,.7)
    m.push(0,.13,.725);runs(m,'氷玉池',0,0,.16);m.pop()
def one(lod,seed,sign,w=2.6,t=.42,b=.84,hc=2.4,st=lambda s,i:None if s=='F' else 'rail',furn=None,d=None,**k):
    return pav(lod,seed,[-w/2,w/2],[-(d or w)/2,(d or w)/2],t=t,b=b,hc=hc,r=.13,st=st,roof_='pyr',sign=sign,sh=.38,furn=furn or (lambda m,X,Z,b:mats(m,[(0,-.2)],b+.006)),steps=k.pop('steps',(('F',0,1.3),)),figs=0,**k)
def chg(lod):m=one(lod,116,'s:淸心亭');m.push(0,0,4.1,0);turtle(m);m.pop();return m
def cwg(lod):return pav(lod,117,[-2.2,-.75,.75,2.2],[-1.,1.],t=.42,b=.85,hc=2.4,st=lambda s,i:None if s in'FB' and i==1 else 'rail',figs=0,sign='s:聚奎亭',steps=(('F',0,1.3),('B',0,1.3)),furn=lambda m,X,Z,b:mats(m,[(-1.4,0),(1.4,0)],b+.006))
def nhj(lod):return one(lod,118,'s:凌虛亭',2.7,.62,1.05)
def soy(lod):
    m=one(lod,119,'s:逍遙亭',2.4,.62,1.02)
    return m
def tae(lod):return one(lod,120,'s:太極亭',2.5,.95,1.32,st=lambda s,i:None if s=='F' else 'rail',steps=(('F',0,1.2),))
def nsj(lod):
    def furn(m,X,Z,b):
        k=b+.013;f_small(-.0+0,-.55)(m,X,Z,b)
        [m.box(X[4]+.25+i*.62,b,-.62,X[4]+.77+i*.62,b+.34,-.10,(LIME,'#b8a890'),.02,.4) for i in range(2)] if 0 else None;Hs.soban(m,1.9,.1,k,0);Hs.soban(m,2.3,-.5,k,.3)
    return pav(lod,121,[-4.2,-2.5,-.85,.85,2.5,4.2],[-1.05,1.05],t=.35,b=.72,hc=2.3,r=.12,st=lambda s,i:{'F':['rail',None,DO,D_,dict(style='plank')],'B':['rail','rail',W_,W_,dict(style='plank')],'L':['rail'],'R':[dict(style='plank')]}[s][i],roof_='gab',sign='s:籠山亭',sh=.36,signoff=.75,rooms=((-.85,2.5,-1.05,1.05),),inner=(('x',-.85,-1.05,1.05,1),),boards=[(-4.12,-.97,-.87,.97),(2.52,-.97,4.12,.97)],steps=(('F',-1.68,1.3),),furn=furn,ov=1.2)
def chh(lod):return pav(lod,122,[-2.4,-.8,.8,2.4],[-.95,.95],t=.40,b=.84,hc=2.35,st=lambda s,i:None if s=='F' and i==1 else 'rail',figs=0,sign='s:翠寒亭',steps=(('F',0,1.3),),furn=lambda m,X,Z,b:mats(m,[(-1.5,0),(1.5,0)],b+.006))
def ary(lod): # two posts stand in the pond
    m=Mesh(123,lod);rg=m.rg;w=2.9;t=.36;m.push(0,0,-.72);tier(m,-2.3,2.3,-1.65,1.05,t,0,rg);slabs(m,-1.95,-1.3,1.95,.70,t,rg,.7);m.pop();m.push(0,0,-2.37,PI);stairs(m,1.4,t,0,rg,n=2,cheek=False);m.pop();m.box(-.6,t-.05,-1.98,.6,t+.24,-1.60,(GRAN,'#dcd4c8'),.03,.6);m.floor(-.6,-1.98,.6,-1.3,t+.24)
    return pav(lod,123,[-w/2,w/2],[-w/2,w/2],t=t,b=.88,hc=2.55,r=.14,st=lambda s,i:None if s=='B' else 'rail',roof_='pyr',sign='s:愛蓮亭',sh=.42,steps=(),ground=False,m=m,wet=lambda x,z:z>0,figs=0,ov=1.3,slope=.74,furn=lambda m,X,Z,b:(seat(m,0,-.2,b+.006,0,'#9a2c34','#d8b04a',1.4,.75,False),sdesk(m,0,.62,b+.006,PI)))
def eoh(lod):
    X=[-4.4,-2.2,0,2.2,4.4];Z=[-2.9,1.4,2.9]
    def st(s,i):return (None if i in(1,2) else 'rail') if s=='F' else ('lift' if i in(1,2) else W_) if s=='B' else (W_ if i==(0 if s=='L' else 1) else None)
    return pav(lod,124,X,Z,t=.60,b=1.02,hc=2.7,r=.145,st=st,out=.95,ov=1.3,hr=2.3,figs=0,big=.8,sign='s:魚水堂',sh=.55,signoff=1.0,steps=(('F',0,1.8),('B',0,1.4)),cl=[(-2.2,1.4),(0,1.4),(2.2,1.4)],rooms=((-4.4,-2.2,-2.9,1.4),(2.2,4.4,-2.9,1.4)),inner=(('x',-2.2,-2.9,1.4,1),('x',2.2,-2.9,1.4,1),('z',1.4,-4.4,-2.2,1),('z',1.4,2.2,4.4,1)),boards=[(-2.18,-2.82,2.18,1.38),(-4.32,1.42,4.32,2.82)],furn=lambda m,X,Z,b:(pscreen(m,0,-2.5,b+.006,['ink%d'%(i%4) for i in range(6)],.44,1.5),seat(m,0,-1.85,b+.006,0,'#9a2c34','#d8b04a',1.7,.9),sdesk(m,0,-1.05,b+.006,PI),mats(m,[(s*1.2,z) for s in(1,-1) for z in(-.4,.5)],b+.006),f_small(-3.3,-2.1)(m,X,Z,b),f_small(3.3,-2.1,c='#2f4f78')(m,X,Z,b)))
def yeg(lod): # tower for Chinese books; closed store below, open reading floor above
    b=2.95;X=[-2.7,0,2.7];Z=[-2.2,0,2.2];t=.45
    def furn(m,X,Z,b):y=b+.006;[bookrack(m,q,-1.85,y,0,1.5,1.7,5) for q in(-1.8,1.8)];sdesk(m,0,-.6,y,0);seat(m,0,.35,y,PI,'#2f4f78','#c8a04a',1.4,.75,False);mats(m,[(-1.6,.8),(1.6,.8)],y);Hs.lampstand(m,.95,-.6,y)
    m=pav(lod,125,X,Z,t=t,b=b,hc=2.55,r=.16,st=lambda s,i:'lift' if s=='F' else (None if s=='R' and i==1 else 'rail' if s=='R' or s=='L' and i==1 else D_),figs=0,ov=1.45,hr=2.2,sign='s:閱古觀',sh=.55,signoff=1.0,steps=(),furn=furn,cl=[(0,0)] if 0 else ())
    rg=m.rg;r=.16;yl=b-.30
    for sd,(a,E,off) in zip('FBRL',sides(np.array(X),np.array(Z),5.4,4.4)):
        m.push(0,0,0,a)
        for i in range(2):
            q=(E[i]+r*.8,E[i+1]-r*.8)
            if sd=='F' and i==1:door_(m,q[0],q[1],t,yl,rg,z=off,open_=1,inz=-1)
            else:fill(m,q,(t,yl),'plank',rg,z=off)
        m.pop()
    m.solid(-2.7,-2.2,2.7,2.2,b-.3,b-.05) if 0 else None
    if lod:return m
    m.quad([-2.6,b-.06,-2.1],[2.6,b-.06,-2.1],[2.6,b-.06,2.1],[-2.6,b-.06,2.1],(PLANK,'#a07a54'),seg=1.4);[beamx(m,-2.6,2.6,b-.04,z,.24,.18) for z in(-1.1,0,1.1)];slabs(m,-2.6,-2.1,2.6,2.1,t+.002,rg,.7)
    for a in(-1.7,0,1.7):bookrack(m,a,-1.8,t+.01,0,1.5,1.8,5)
    [chest(m,-2.2,z,t+.01,PI/2) for z in(-.6,.7)];n=10;run=.27;Rr=(b-t)/n;x=2.7+.62 # open stair along the east side, up to the railing gap
    for i in range(n):yy=t+(i+1)*Rr;z=2.55-(i+1)*run;m.box(x-.42,yy-.05,z-.02,x+.42,yy,z+run,(PLANK,'#b08a62'),.006,.5,ax=0);m.floor(x-.42,z-.01,x+.42,z+run,yy)
    for s in(1,-1):m.beam([x+s*.45,t,2.55],[x+s*.45,b,2.55-n*run],.07,.26,(PAINT,REDD),bv=.008)
    zt=2.55-n*run;m.box(2.6,b-.10,zt-1.0,x+.48,b,zt+.02,(PLANK,'#b08a62'),.006,.6);m.floor(2.6,zt-1.0,x+.48,zt+.02,b);[m.box(x+.36,-.2,q-.06,x+.48,b,q+.06,(PAINT,REDD),.01,.8) for q in(zt-.9,zt)]
    return m
def gae(lod):return pav(lod,126,[-3.6,-1.2,1.2,3.6],[-1.9,1.9],t=.42,b=.80,hc=2.45,st=lambda s,i:(DO if i==1 else W_) if s=='F' else (W_ if s=='B' else V_),figs=0,sign='s:皆有窩',sh=.46,rooms=((-3.6,3.6,-1.9,1.9),),steps=(('F',0,1.5),),furn=lambda m,X,Z,b:([bookrack(m,q,-1.55,b+.013,0,1.6,1.65,5) for q in(-2.6,-.9,.9,2.6)],[bookrack(m,s*3.28,.1,b+.013,-s*PI/2,1.5,1.65,5) for s in(1,-1)],sdesk(m,-1.7,.9,b+.013,0),sdesk(m,1.7,.9,b+.013,0)))
def ste(lod): # Sajeonggi stele house (1690)
    m=pav(lod,127,[-1.15,1.15],[-1.15,1.15],t=.55,b=.56,hc=2.6,r=.13,st=lambda s,i:dict(style='bars'),out=.65,figs=0,hr=1.4,big=.6,ov=1.05,steps=(('F',0,1.2),),boards=[],ceil=True);m.box(-.62,.5,-.36,.62,.92,.36,(GRAN,GR),.03,.5);m.box(-.40,.92,-.13,.40,2.35,.13,(GRAN,'#8a8680'),.02,.6);m.box(-.52,2.35,-.24,.52,2.62,.24,(GRAN,GR),.05,.5);m.push(0,0,.131);runs(m,'四井記',0,2.12,.17,col=(GRAN,'#e8e4d8'));[runs(m,'朕聞古之帝王'[:1]*0+'一二三四',.0,1.9,.001) for _ in()];m.pop();return m
# ---- gate, hedge, terraces
def hedge(m,x0,x1,z,h,y=0): # clipped living screen tied to a bamboo frame
    if m.lod:m.box(x0,y-.2,z-.28,x1,y+h,z+.28,(CLOTH,'#47683a'),0,1);m.solid(x0,z-.3,x1,z+.3,y-.5,y+h);return
    rg=m.rg;g=leafball('hclump',46,.30,.13,'#527a3e',flat=.95);O=[]
    for x in np.arange(x0+.14,x1-.05,.24):
        for yy in np.arange(y+.05,y+h-.1,.25):
            for s in(1,-1):O.append((x+rg.normal(0,.04),yy+rg.normal(0,.03),z+s*.15))
    m.scatter(g,np.array([rotm(rg.uniform(0,6.28),rg.uniform(-.5,.5))*rg.uniform(.8,1.08) for _ in O]),np.array(O),tint=.16);bam=(PLANK,'#c8ac62');m.box(x0+.05,y-.1,z-.14,x1-.05,y+h-.10,z+.14,(CLOTH,'#26361e'),0,1)
    for s in(1,-1):
        for yy in(.35,.35+(h-.5)/2,h-.12):m.tube([[x0-.05,y+yy,z+s*.36],[x1+.05,y+yy,z+s*.36]],.022,bam,7,seg=1.2)
        for x in np.arange(x0,x1+.01,(x1-x0)/max(1,round((x1-x0)/.9))):m.tube([[x,y-.1,z+s*.34],[x,y+h+.06,z+s*.34]],.026,bam,7,seg=1.2)
    m.solid(x0,z-.38,x1,z+.38,y-.5,y+h)
def eos(lod):
    m=Mesh(130,lod);rg=m.rg;w=2.7;b=.22;hc=3.15;yc=b+hc;R_=(PAINT,RED);m.box(-w/2-.75,-.5,-1.05,w/2+.75,b,1.05,(GRAN,GR),.03,.6,ax=0);m.floor(-w/2-.75,-1.05,w/2+.75,1.05,b);m.push(0,0,1.05);m.pop();m.box(-1.,-.1,1.05,1.,.12,1.4,(GRAN,'#dcd4c8'),.02,.5)
    for s in(1,-1):
        x=s*w/2;m.box(x-.30,b-.05,-.52,x+.30,b+.42,.52,(GRAN,'#e8e2d6'),.03,.4);artbox(m,x-.19,b+.42,-.19,x+.19,yc-.55,.19,'red') if 'red' in AR else m.box(x-.19,b+.42,-.19,x+.19,yc+.02,.19,R_,.012,.8);m.solid(x-.3,-.5,x+.3,.5,-1,5)
        for q in(1,-1):m.beam([x,b+.42,q*.48],[x,b+1.55,q*.20],.13,.15,R_,bv=.01)
    artbox(m,-w/2-.55,yc-.42,-.13,w/2+.55,yc,.13,'beam2');m.box(-w/2-.75,yc,-.24,w/2+.75,yc+.12,.24,(PAINT,GRN),.012,.8,ax=0)
    fill(m,(-w/2+.19,w/2-.19),(b,yc-.42),'plank',rg,open_=1)
    n=7
    for i in range(n): # close-set bracket arms in three tiers
        x=-w/2-.45+(w+.9)*i/(n-1);m.box(x-.14,yc+.12,-.16,x+.14,yc+.26,.16,(PAINT,GRN),.01,.4)
        for j in range(3):
            q=.30+j*.24;y=yc+.26+j*.20;m.box(x-.055,y,-q,x+.055,y+.13,q,(PAINT,[RED,'#2f5f9a',GRN][j]),.008,.5);m.box(x-.22-.03*j,y+.03,-.045,x+.22+.03*j,y+.13,.045,(PAINT,GRN),.006,.5)
            for s in(1,-1):m.box(x-.075,y+.13,s*(q-.07)-.07,x+.075,y+.20,s*(q-.07)+.07,(PAINT,RED),.006,.4);(m.push(x,y-.02,s*(q-.30),-s*PI/2 if 0 else (-PI/2 if s>0 else PI/2)),artpoly(m,WING*[.62,.62],.07,'wing',b=0),m.pop()) if not lod else None
    yt=yc+.26+.62
    for s in(1,-1):m.tube([[-w/2-.75,yt+.10,s*.70],[w/2+.75,yt+.10,s*.70]],.10,(PAINT,GRN),12,seg=1.)
    for s in(1,-1):m.tube([[s*(w/2+.68),yt+.10,-.75],[s*(w/2+.68),yt+.10,.75]],.10,(PAINT,GRN),12,seg=1.)
    m.quad([-w/2-.7,yt+.02,-.7],[w/2+.7,yt+.02,-.7],[w/2+.7,yt+.02,.7],[-w/2-.7,yt+.02,.7],(PAINT,'#2a4a3c'));roof(m,w+1.36,1.4,0,yt+.10,ov=1.12,lift=.52,figs=3,slope=.72,big=.72,p=.29);board_(m,'s:魚水門',.46,yc-.02,.62,.16)
    for s in(1,-1): # low side gates with rounded roofs, for everyone else
        m.push(s*3.55,0,0);m.box(-.85,-.5,-.6,.85,.12,.6,(GRAN,GR),.03,.6,ax=0);m.floor(-.85,-.6,.85,.6,.12)
        for q in(1,-1):m.box(q*.58-.09,.10,-.09,q*.58+.09,2.0,.09,R_,.01,.8);m.solid(q*.58-.12,-.12,q*.58+.12,.12,-1,3);m.box(q*.58-.05,.12,-.03,q*.58+.05,1.95,-q*0+.5,(PAINT,'#7a3a28'),.006,.6) if 0 else None
        a=sp(0,PI,15);m.tube(np.c_[-np.cos(a)*.60,1.95+np.sin(a)*.24,a*0],.075,R_,10,seg=.8);m.box(-.80,1.92,-.10,.80,2.02,.10,(PAINT,GRN),.01,.6,ax=0) if 0 else None
        for j,(rr,ct) in enumerate(((.55,0),)):
            A=sp(-.10,PI+.10,15);P=np.array([[[-np.cos(t)*1.05,2.28+np.sin(t)*.34-.06*(abs(z)/.62)**2*3,z] for z in sp(-.62,.62,7)] for t in A]);U=P[:,:,[0,2]]/1.2;m.grid(P,U,(CLAY,'#9a9a9a'),flip=np.cross(P[7+1,3]-P[7,3],P[7,4]-P[7,3])[1]<0);P2=P-[0,.09,0];m.grid(P2,U,(PAINT,'#357a64'),flip=np.cross(P[7+1,3]-P[7,3],P[7,4]-P[7,3])[1]>0)
        if not lod:
            for t in A[1:-1]:m.tube([[-np.cos(t)*1.05,2.30+np.sin(t)*.34-.06*(abs(z)/.62)**2*3,z] for z in sp(-.64,.64,9)],.055,(CLAY,'#8e8e8e'),8,seg=.5)
        P=[[-np.cos(t)*1.05,2.40+np.sin(t)*.34,0] for t in A];m.tube(P,.10,(LIME,'#f1ecdf'),8,seg=.6);m.pop()
        x0,x1=sorted((s*4.5,s*11.5));hedge(m,x0,x1,0,1.75);x0,x1=sorted((s*1.95,s*2.75));hedge(m,x0,x1,0,1.75)
    return m
GRS=(EARTH,'#8a8a58')
def ter(lod): # five planted terraces up to Juhamnu; origin on the gate axis, z=0 at the foot of the first wall
    m=Mesh(131,lod);rg=m.rg;x0,x1=-16.5,16.5;h=.8;dz=2.5
    for i in range(5):
        y=(i+1)*h;z=-i*dz;zb=-(i+1)*dz if i<4 else -13.6
        if lod:m.box(x0,y-1.6,z-.4,x1,y,z,(GRAN,GR),0,3)
        else:
            for a,c in((x0,-1.35),(1.35,x1)):st2(m,a,c,y-.22,y,z+.03,rg,big=True);st2(m,a,c,y-.52,y-.22,z,rg);st2(m,a,c,y-h-.12,y-.52,z+.01,rg)
        for a,c in((x0+.3,-1.35),(1.35,x1-.3)):m.quad([a,y-.03,z-.35],[c,y-.03,z-.35],[c,y-.03,zb],[a,y-.03,zb],GRS if i<4 else (EARTH,'#cbb48e'),seg=1.2)
        for s,X in((PI/2,x1),(-PI/2,x0)): # stepped side walls
            m.push(X,0,(z+zb)/2,s);L=(z-zb)/2+.02;(m.box(-L,y-2.4,-.4,L,y,0,(GRAN,GR),0,3) if lod else (st2(m,-L,L,y-.22,y,.03,rg,big=True),st2(m,-L,L,y-.8,y-.22,0,rg),st2(m,-L,L,y-2.4,y-.8,.01,rg,big=True)));m.pop()
        [m.floor(a,zb,c,z+.02,y) for a,c in((x0,-1.24),(1.24,x1))];m.floor(-1.24,-13.6,1.24,-9.98,y) if i==4 else None
        if not lod and i<4:
            [sod(m,a,zb+.1,c,z-.5,y-.04,420) for a,c in((x0+.4,-1.6),(1.6,x1-.4))]
            O=[(rg.uniform(a,c),y-.02,z-.45-rg.uniform(.25,1.7)) for a,c in((x0+.7,-1.9),(1.9,x1-.7)) for _ in range(13)];cc=['#c83c54','#f0e6e0','#e89ab0'];[rowof(m,PEO(cc[j],j),O[j::3],(.8,1.25)) for j in range(3)];rowof(m,BUS(),[(rg.uniform(a,c),y-.02,z-rg.uniform(.7,1.9)) for a,c in((x0+.7,-1.9),(1.9,x1-.7)) for _ in range(5)],(.7,1.2))
    n=22;H_=4.0;run=(4*dz+.0)/ (n-1) # central steps between low cheek stones
    if lod:
        m.beam([0,-.1,.6],[0,3.95,-10.2],2.5,.3,(GRAN,GR),bv=0)
    else:
        for i in range(n):y=(i+1)*H_/n;z=.10-i*run;st2(m,-1.2,1.2,y-H_/n-.02,y,z,rg,big=True,dep=.55)
        for s in(1,-1):m.beam([s*1.33,-.05,.5],[s*1.33,4.02,-10.25],.26,.42,(GRAN,'#e8e2d6'),bv=.02)
    [m.floor(-1.2,.10-(i+1)*run-.02,1.2,.10-i*run,(i+1)*H_/n) for i in range(n)]
    for s in(1,-1):m.solid(s*1.33-.13,-10.4,s*1.33+.13,.0,-1,.9)
    return m
def bte(lod): # three low flower steps with set stones, south of Buyongjeong
    m=Mesh(132,lod);rg=m.rg;x0,x1=-9,9
    for i in range(3):
        y=(i+1)*.55;z=i*1.7;ze=z+1.7 if i<2 else z+1.5
        m.push(0,0,z,PI)
        if lod:m.box(x0,y-1.2,-.4,x1,y,0,(GRAN,GR),0,3)
        else:st2(m,x0,x1,y-.20,y,.03,rg,big=True);st2(m,x0,x1,y-.68,y-.20,0,rg)
        m.pop();m.quad([x0+.2,y-.03,ze],[x1-.2,y-.03,ze],[x1-.2,y-.03,z+.3],[x0+.2,y-.03,z+.3],GRS,seg=1.2);m.floor(x0,z,x1,ze,y);m.solid(x0,z,x1,z+.3,y-1,y+.02) if 0 else None
        for s in(PI/2,-PI/2):m.push(x1 if s>0 else x0,0,(z+ze)/2,s);L=(ze-z)/2;(m.box(-L,y-1.4,-.4,L,y,0,(GRAN,GR),0,3) if lod else st2(m,-L,L,y-.9,y,.0,rg));m.pop()
        if not lod:
            sod(m,x0+.3,z+.5,x1-.3,ze-.1,y-.04,420)
            O=[(rg.uniform(x0+.6,x1-.6),y-.02,z+rg.uniform(.6,1.3)) for _ in range(14)];[rowof(m,PEO(c,j),O[j::3]) for j,c in enumerate(['#c83c54','#f0e6e0','#e89ab0'])]
            for q in(-5.5,0,5.5):
                if i==1:m.push(q,y-.03,z+.95);oddstone(m,rg);m.pop()
    return m
def tuft(q):
    r=np.random.default_rng(12)
    for i in range(5):a=r.uniform(0,6.28);h=r.uniform(.14,.30);l=r.uniform(.05,.16);d=np.array([math.cos(a),0,math.sin(a)]);s=np.array([-d[2],0,d[0]])*.012;P=[d*.02-s,d*.02+s,d*l+[0,h,0]];N=np.tile(d*.2+[0,.95,0],(6,1));q.add(np.array(P+P),N,np.array(P+P)[:,[0,1]],[[0,1,2],[3,5,4]],(CLOTH,'#74863e'))
def sod(m,x0,z0,x1,z1,y,n):
    rg=m.rg;O=np.c_[rg.uniform(x0,x1,n),np.full(n,y),rg.uniform(z0,z1,n)];m.scatter(proto(tuft,'tuft'),np.array([rotm(rg.uniform(0,6.28))*rg.uniform(.8,1.5) for _ in O]),O,tint=.22)
def oddstone(m,rg): # weathered stone set in a carved trough
    m.box(-.42,0,-.34,.42,.44,.34,(GRAN,'#ded5c8'),.04,.4);rock(m,rg,0,.42,0,.26,1.0,.20,(GRAN,'#8a8a88'),9,.30);m.solid(-.42,-.34,.42,.34,-.2,1.2)
def rock(m,rg,x,y,z,rx,h,rz,mat,seed=1,amp=.18,n=22,flat=None,face=None): # face: a plane z the front does not pass; boulder: noisy squashed sphere
    k=np.random.default_rng(seed);W=[(k.normal(size=3)*q,k.uniform(0,6.28),amp/(1+j*.55)) for j,q in enumerate((1.6,1.9,3.1,3.6,5.7,6.5,10,12))];th=sp(0,2*PI,n*2+1);ph=sp(-PI/2,PI/2,n+1);D=np.stack([np.cos(ph)[None]*np.sin(th)[:,None],np.sin(ph)[None]+0*th[:,None],np.cos(ph)[None]*np.cos(th)[:,None]],-1);r=1+sum(a*np.sin(D@f+o) for f,o,a in W);P=D*r[...,None]*[rx,h/2,rz]+[x,y+h/2,z]
    if flat is not None:P[...,1]=np.minimum(P[...,1],flat+.25*(P[...,1]-flat).clip(0))
    if face is not None:P[...,2]=np.minimum(P[...,2],face+.008*(P[...,2]-face).clip(0))
    N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9;s_=np.sign((N*(D)).sum(-1).mean());m.grid(P,np.stack([th[:,None]*rx+0*ph,ph[None]*h/2+0*th[:,None]],-1)/1.6,mat,flip=s_<0);return P
# ---- ponds
LP=None
def lotus_(m,O,fl=.4,tall=.45):
    if m.lod or not len(O):return
    q=Mesh(1,0);src=yeon.__code__;rg=m.rg
    global LP
    if LP is None:
        t=Mesh(64,0);import inspect;s_=inspect.getsource(yeon);a=s_.index('    def pad_(q)');b=s_.index('    O=[];M=[];F=[]');g=dict(globals());exec('def _f():\n'+s_[a:b]+'    return pad_,flo\n',g);LP=g['_f']()
    M=[];Q=[];F=[]
    for x,y,z in O:
        up=rg.random()<tall;yy=y+.02 if not up else y+rg.uniform(.2,.62);s=rg.uniform(.45,.95);Q.append((x,yy,z));M.append(rotm(rg.uniform(0,6.3),rg.normal(0,.18 if up else .01),0)*s)
        if up:m.tube([[x,y-.05,z],[x+rg.normal(0,.03),yy,z]],.008,(CLOTH,'#5a8048'),4)
        if up and rg.random()<fl:F.append((x+.3,yy+.25,z+.1))
    m.scatter(proto(LP[0],'lotuspad'),np.array(M),np.array(Q),tint=.25)
    if F:m.scatter(proto(LP[1],'lotus'),np.array([np.eye(3)*rg.uniform(.9,1.3) for _ in F]),np.array(F),tint=.12)
def pond(lod,seed,P,yw=-.62,dep=1.5,lot=0,isle=None,cop=.46,top=.10): # P: outline, counter-clockwise seen from above with x right and z down-page reversed; walls face inward
    m=Mesh(seed,lod);rg=m.rg;P=np.asarray(P,float);n=len(P);c=P.mean(0)
    for i in range(n):
        a,b=P[i],P[(i+1)%n];L=np.linalg.norm(b-a);d=(b-a)/L;nn=np.array([-d[1],d[0]]);nn=nn if nn@(c-(a+b)/2)>0 else -nn;ang=math.atan2(nn[0],nn[1]);mid=(a+b)/2;m.push(mid[0],0,mid[1],ang);H=L/2+(.02 if n<8 else .06)
        if lod:m.box(-H,-dep,-cop,H,top,0,(GRAN,GR),0,3)
        else:
            o=cop if n<8 else .03;st2(m,-H-o,H+o,top-.24,top,.05,rg,big=True,dep=cop);st2(m,-H,H,top-.62,top-.24,0,rg,big=True,dep=.25);st2(m,-H,H,-dep,top-.62,.0,rg,big=True,dep=.25);m.box(-H-o,-1.5,-cop-.02,H+o,top-.03,-cop+.10,(GRAN,'#c8c0b4'),.01,.8,ax=0)
        m.floor(-H-.4,-cop,H+.4,.05,top);m.pop()
    if n==4:x0,z0=P.min(0);x1,z1=P.max(0);m.quad([x0,yw,z1],[x1,yw,z1],[x1,yw,z0],[x0,yw,z0],(GLAZE,'#1a2a24'),seg=1.3 if not lod else 9)
    else:
        for i in range(n):
            a,b=P[i],P[(i+1)%n]
            if (a-c)[0]*(b-c)[1]-(a-c)[1]*(b-c)[0]>0:a,b=b,a
            V=np.array([[c[0],yw,c[1]],[(a+c)[0]/2,yw,(a+c)[1]/2],[(b+c)[0]/2,yw,(b+c)[1]/2],[a[0],yw,a[1]],[b[0],yw,b[1]]]);m.add(V,np.tile([0,1.,0],(5,1)),V[:,[0,2]]/2,[[0,1,2],[1,3,4],[1,4,2]],(GLAZE,'#1a2a24'))
    z0,z1=P[:,1].min(),P[:,1].max();k=max(1,int((z1-z0)/1.2)) if n>4 else 1 # keep walkers out of the water
    for i in range(k):
        a=z0+(z1-z0)*i/k;b=z0+(z1-z0)*(i+1)/k;xs=[]
        for zz in(a+1e-4,b-1e-4):
            for j in range(n):
                p,q=P[j],P[(j+1)%n]
                if (p[1]-zz)*(q[1]-zz)<0:t=(zz-p[1])/(q[1]-p[1]);xs.append(p[0]+(q[0]-p[0])*t)
        if len(xs)>1:m.solid(min(xs),a,max(xs),b,-3,.62)
    if isle:
        x,z,R=isle;q=20
        for i in range(q):
            a=(i+.5)*2*PI/q;m.push(x,0,z,a);L=R*math.tan(PI/q);(m.box(-L,-dep,R-.4,L,.06,R,(GRAN,GR),0,3) if lod else (st2(m,-L-.02,L+.02,-.22,.06,R+.04,rg,big=True),st2(m,-L,L,-.62,-.22,R,rg,big=True),st2(m,-L,L,-dep,-.62,R,rg,big=True)));m.pop()
        rr=sp(0,R-.3,5);a=sp(0,2*PI,q*2+1);G=np.stack([x+rr[None]*np.sin(a)[:,None],.02+.42*(1-(rr[None]/R)**2)+0*a[:,None],z+rr[None]*np.cos(a)[:,None]],-1);m.grid(G,G[...,[0,2]]/1.5,GRS,flip=True if np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2])[1]<0 else False);sod(m,x-R*.6,z-R*.6,x+R*.6,z+R*.6,.24,int(26*R*R)) if not lod else None;rowof(m,BUS(),[(x+R*.55*math.sin(t),.2,z+R*.55*math.cos(t)) for t in(.5,1.7,3.3,4.6,5.6)],(.7,1.15))
    if lot and not lod:
        O=[];lo,hi=P.min(0)+.5,P.max(0)-.5;pc=[(rg.uniform(lo[0],hi[0]),rg.uniform(lo[1],hi[1]),rg.uniform(.10,.20)*(hi-lo).max()) for _ in range(6)]
        def ins(x,z):
            for i in range(n):
                a,b=P[i],P[(i+1)%n];e=b-a;L=np.linalg.norm(e);nn=np.array([-e[1],e[0]])/L;nn=nn if nn@(c-a)>0 else -nn
                if nn@(np.array([x,z])-a)<.45:return False
            return True
        g=0
        while len(O)<lot and g<lot*30:
            g+=1;q=pc[rg.integers(6)];x,z=q[0]+rg.normal(0,q[2]),q[1]+rg.normal(0,q[2])
            if ins(x,z) and not(isle and math.hypot(x-isle[0],z-isle[1])<isle[2]+.5):O.append((x,yw,z))
        lotus_(m,O)
    return m
rect=lambda w,d:[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
circ=lambda R,n=28:[(R*math.sin(a),R*math.cos(a)) for a in np.arange(n)*2*PI/n]
def carp(m,w=1.0): # fish cut in low relief on a corner stone
    if m.lod:return
    m.box(-.80,-.42,-.3,.80,.10,.0,(GRAN,'#e6decf'),.02,.5);t=sp(0,1,16);X=-.42+.84*t;up=.13*np.sin(PI*t**.75)+.01;y=.02*np.sin(t*5);Q=[(x,-.17+a+b) for x,a,b in zip(X,y,up)]+[(x,-.17+a-b) for x,a,b in zip(X[::-1],y[::-1],up[::-1])];m.push(0,0,.015);m.poly(Q[1:-1],.05,(GRAN,'#c4bba9'),.012);m.poly([(.36,-.17),(.62,-.02),(.54,-.17),(.62,-.32)],.045,(GRAN,'#c4bba9'),.01);m.poly([(-.05,-.05),(.10,.055),(.20,-.05)],.04,(GRAN,'#c4bba9'),.008);m.lathe([(0,.045),(.018,.04),(.02,.0)],(GRAN,'#5a5248'),8,-.30,-.15,.0) if 0 else m.box(-.315,-.155,.02,-.285,-.125,.036,(GRAN,'#4a4238'),.006);[m.tube([[q,-.06,.028],[q+.03,-.17,.036],[q,-.28,.028]],.008,(GRAN,'#a89e8c'),5) for q in(-.18,-.08,.02,.12,.22)];m.pop()
def bup(lod):
    m=pond(lod,140,rect(34.5,29.4),lot=230,isle=(0,0,4.5));m.push(17.24,0,14.68,PI+PI/2 if 0 else -PI/2);m.pop()
    m.push(16.0,0,14.70,PI);carp(m);m.pop();return m
def hmp(lod):a=sp(-PI/2,PI/2,15);return pond(lod,143,[(5*math.sin(t),-5*math.cos(t)) for t in a],lot=26) # flat side to the south
def brg(lod): # stone slab bridge over the garden stream
    m=Mesh(146,lod);rg=m.rg
    for i in range(4):m.box(-1.0+i*.5+.006,.0,-1.9,-.5+i*.5-.006,.24,1.9,(GRAN,'#ded5c8'),.02,.6,ax=2)
    for s in(1,-1):m.box(-1.25,-1.3,s*1.75-.3,1.25,.0,s*1.75+.3,(GRAN,GR),.03,.6,ax=0)
    m.floor(-1.05,-1.95,1.05,1.95,.24);return m
def pdy(lod): # paddy and the straw-roofed pavilion Cheonguijeong on its stone island
    m=Mesh(147,lod);rg=m.rg;W,D=8.6,7.2
    for a,L,o in((0,W/2+.4,D/2+.4),(PI,W/2+.4,D/2+.4),(PI/2,D/2,W/2+.4),(-PI/2,D/2,W/2+.4)):m.push(0,0,0,a);(m.box(-L,-.8,o-.4,L,.34,o,(GRAN,GR),0,3) if lod else (st2(m,-L,L,.10,.34,o,rg,big=True,dep=.4),st2(m,-L,L,-.8,.10,o-.02,rg,dep=.2),m.box(-L,-.2,o-.42,L,.2,o-.3,(GRAN,'#b8b0a4'),.01,.8,ax=0)));m.pop()
    m.quad([-W/2,.16,D/2],[W/2,.16,D/2],[W/2,.16,-D/2],[-W/2,.16,-D/2],(GLAZE,'#2a3022'),seg=1.2);m.floor(-W/2-.4,-D/2-.4,W/2+.4,D/2+.4,.10)
    if not lod: # rice in rows
        def rice(q):
            r=np.random.default_rng(2)
            for i in range(9):a=r.uniform(0,6.28);h=r.uniform(.42,.62);l=r.uniform(.06,.2);d=np.array([math.cos(a),0,math.sin(a)]);s=np.array([-d[2],0,d[0]])*.012;P=[d*.01-s,d*.01+s,d*l*.5+[0,h*.7,0]+s*.8,d*l*.5+[0,h*.7,0]-s*.8,d*l*1.3+[0,h*.92,0]];N=np.tile(d*.4+[0,.8,0],(10,1));q.add(np.array(P+P),N,np.array(P+P)[:,[0,1]],[[0,1,2],[0,2,3],[3,2,4],[5,7,6],[5,8,7],[8,9,7]],(CLOTH,'#8aa048'))
        O=[(x+rg.normal(0,.02),.14,z+rg.normal(0,.02)) for x in np.arange(-W/2+.3,W/2-.1,.27) for z in np.arange(-D/2+.3,D/2-.1,.30) if not(abs(x)<2.05 and abs(z)<2.05) and not(abs(x)<.75 and z>0)];m.scatter(proto(rice,'rice'),np.array([rotm(rg.uniform(0,6.28))*rg.uniform(.85,1.15) for _ in O]),np.array(O),tint=.14)
    tier(m,-1.8,1.8,-1.8,1.8,.40,0,rg);m.box(-.45,.30,1.75,.45,.46,D/2+.5,(GRAN,'#ded5c8'),.03,.6,ax=2);m.floor(-.45,1.7,.45,D/2+.55,.46);b=.80;w=2.1;yc=b+2.0;t=.40
    for x in(-w/2,w/2):
        for z in(-w/2,w/2):m.box(x-.17,t-.05,z-.17,x+.17,t+.2,z+.17,(GRAN,'#e8e2d6'),.02,.5);column(m,x,z,t+.18,yc,.10,base=False);m.solid(x-.1,z-.1,x+.1,z+.1,-1,3.4)
    S=sides(np.array([-w/2,w/2]),np.array([-w/2,w/2]),w,w);frame_(m,S,b,.2)
    for k,(a,E,off) in enumerate(S):m.push(0,0,0,a);artbox(m,-w/2+.08,yc-.24,off-.07,w/2-.08,yc,off+.07,'beam2');k and nangan(m,(-w/2+.1,off),(w/2-.1,off),b,.46);m.pop()
    umaru(m,-w/2+.06,-w/2+.06,w/2-.06,w/2-.06,b+.005) if not lod else m.quad([-1,b,1],[1,b,1],[1,b,-1],[-1,b,-1],(PLANK,'#8a6a48'));m.floor(-w/2,-w/2,w/2,w/2,b)
    a=np.arange(8)*PI/4+PI/8;R=1.42;P=[[R*math.sin(t),yc+.10,R*math.cos(t)] for t in a];[m.beam(P[i],P[(i+1)%8],.13,.16,(PAINT,GRN),bv=.01) for i in range(8)] # eight-sided plate under a round roof
    for t in a:m.tube([[.05*math.sin(t),yc+1.42,.05*math.cos(t)],[2.05*math.sin(t),yc-.06,2.05*math.cos(t)]],.045,(PAINT,GRN),8,seg=.8)
    for t in a+PI/8:m.tube([[.05*math.sin(t),yc+1.42,.05*math.cos(t)],[2.05*math.sin(t),yc-.06,2.05*math.cos(t)]],.045,(PAINT,GRN),8,seg=.8)
    th=(CLOTH,'#c2a05a');n=48;q=sp(0,2*PI,n+1);pr=[(0,1.78),(.16,1.74),(.5,1.50),(1.0,1.10),(1.6,.55),(2.12,.05),(2.24,-.10),(2.22,-.22),(2.05,-.16),(1.4,.42),(.6,1.12),(0,1.42)]
    G=np.array([[[r_*(1+.012*math.sin(9*t+y_*4))*math.sin(t),yc+.06+y_+.02*math.sin(7*t+r_*3)*(r_>.3),r_*(1+.012*math.sin(9*t+y_*4))*math.cos(t)] for r_,y_ in pr] for t in q]);U=np.stack([q[:,None]*2+0*G[...,0],G[...,1]*1.2],-1);m.grid(G,U,th,flip=np.cross(G[1,3]-G[0,3],G[0,4]-G[0,3])[1]<0)
    if not lod:
        def straw(g):
            r=np.random.default_rng(8)
            for i in range(16):x=r.uniform(-.13,.13);L=r.uniform(.30,.46);w_=.007;y0=r.uniform(-.005,.02);P=[[x-w_,y0+.012,0],[x+w_,y0+.012,0],[x+w_*.6+r.normal(0,.01),y0+.004,L],[x-w_*.6,y0+.004,L]];g.add(np.array(P),np.tile([0,1.,.1],(4,1)),np.array(P)[:,[0,2]],[[0,2,1],[0,3,2]],(CLOTH,'#d2b26a'))
        O=[];M=[];sl=[(r_,y_) for r_,y_ in pr[1:7]];d=0
        for (ra,ya),(rb,yb) in zip(sl[:-1],sl[1:]):
            L=math.hypot(rb-ra,yb-ya);k=max(1,int(L/.17));pt=math.atan2(ya-yb,rb-ra)
            for j in range(k):
                f=j/k;r_=ra+(rb-ra)*f;y_=ya+(yb-ya)*f;c=max(6,int(2*PI*r_/.20))
                for i in range(c):t=(i+rg.uniform(-.3,.3))*2*PI/c;O.append((r_*math.sin(t),yc+.075+y_,r_*math.cos(t)));M.append(rotm(t+rg.normal(0,.08),pt+rg.normal(-.03,.03)))
        m.scatter(proto(straw,'straw'),np.array(M),np.array(O),tint=.22);[m.tube(np.c_[r_*np.sin(q),np.full(n+1,yc+.11+y_),r_*np.cos(q)],.012,(CLOTH,'#a8884a'),5,cap=False) for r_,y_ in((.62,1.41),(1.1,1.02),(1.55,.60),(1.95,.22))]
    m.push(0,0,0);board_(m,'s:淸漪亭',.32,yc+.10,w/2+.40,.18);m.pop();return m
def oam(lod): # Soyoam: the carved boulder, its curved channel and little fall, pool to the south
    m=Mesh(148,lod);rg=m.rg;mt=(GRAN,'#b9b0a2');n=18 if lod else 46
    x=sp(-4.2,4.2,n*2+1);z=sp(-3.0,2.6,n+n//2+1);X,Z=np.meshgrid(x,z,indexing='ij');k=np.random.default_rng(4);nz=sum(a*np.sin(X*f[0]+Z*f[1]+o) for f,o,a in[(k.normal(size=2)*q,k.uniform(0,6),.10/(1+j*.6)) for j,q in enumerate((.9,1.3,2.4,3.2,5,7))])
    e=np.maximum((np.abs(X)/4.1)**3,(np.abs(Z+.25)/2.7)**3);H=1.02+nz-1.6*np.clip(e,0,1.4)**1.5+.55*np.exp(-((X-2.6)**2+(Z+1.6)**2)/1.8)+.7*np.exp(-((X+2.7)**2+(Z+1.7)**2)/1.6);
    C=np.array([[-3.9,-1.9],[-2.4,-1.35],[-1.55,-.3],[-.9,.55],[.2,.85],[1.1,.35],[1.5,-.35],[2.0,-.2],[2.05,.9],[2.0,1.7]]);Q=[];
    for i in range(len(C)-1):
        for t in sp(0,1,14)[:-1]:
            p0,p1,p2,p3=C[max(i-1,0)],C[i],C[i+1],C[min(i+2,len(C)-1)];Q.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    Q=np.array(Q);bed_=1.02-.10*np.arange(len(Q))/len(Q);D=np.sqrt((X[...,None]-Q[:,0])**2+(Z[...,None]-Q[:,1])**2);ix=D.argmin(-1);dm=D.min(-1);cut=bed_[ix]-.20;f=np.clip((dm-.20)/.12,0,1);f=f*f*(3-2*f);near=np.clip((dm-.3)/.7,0,1);H=np.where(True,(H*near+(bed_[ix]+.02)*(1-near)),0);H=np.where(Z<1.6,cut*(1-f)+H*f,H);H=np.where(Z>1.56,H-(Z-1.56)*np.where(dm<.6,4.2,2.6),H)
    P=np.stack([X,H,Z],-1);N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));m.grid(P,P[...,[0,2]]/1.6,mt,flip=N[...,1].mean()<0)
    s=Q[Q[:,1]<=1.62];d=np.gradient(s,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.c_[-d[:,1],d[:,0]]*.24;yw=bed_[:len(s)]-.09;W_L,W_R=np.c_[s[:,0]+nn[:,0],yw,s[:,1]+nn[:,1]],np.c_[s[:,0]-nn[:,0],yw,s[:,1]-nn[:,1]];G=np.stack([W_L,W_R],1);wt=(GLAZE,'#3a4a44');m.grid(G,G[...,[0,2]],wt,flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0)
    a=np.array([[s[-1][0]-.19+.38*u,yw[-1]*(1-v)+(-.32)*v,s[-1][1]+.05+.40*math.sqrt(v)] for u in sp(0,1,5) for v in sp(0,1,9)]).reshape(5,9,3);m.grid(a,a[...,[0,1]],(GLAZE,'#8fa29e'),flip=np.cross(a[1,3]-a[0,3],a[0,4]-a[0,3])[2]<0) # the fall
    m.push(-2.05,0,-.0);m.pop()
    # upright face with the inscriptions, on the big rock behind
    rock(m,rg,.3,-.4,-3.75,3.4,3.3,1.05,mt,7,.07,34 if not lod else 14);m.box(-1.75,.75,-2.95,2.15,2.35,-2.36,mt,.16,.5,ax=0);m.push(0,0,-2.352);runs(m,'玉流川',.95,1.50,.40);[runs(m,t,-.42-i*.24,1.62,.19,vert=True) for i,t in enumerate(('飛流三百尺','遙落九天來','看是白虹起','翻成萬壑雷'))];m.pop()
    for q in((-4.4,-1.9,.8,1.0,.7,3),(3.9,-2.2,1.0,1.2,.9,5),(4.3,1.2,.8,.8,.7,8),(-3.9,1.5,.9,.7,.7,11),(.3,2.6,.5,.5,.4,13),(4.5,3.4,.6,.6,.5,17),(-.9,4.3,.5,.4,.5,19)):rock(m,rg,q[0],-.3,q[1],q[2],q[3]+.3,q[4],mt,q[5],.14,16 if not lod else 7);m.solid(q[0]-q[2]*.8,q[1]-q[4]*.8,q[0]+q[2]*.8,q[1]+q[4]*.8,-1,q[3]+.3)
    # pool below, edged with fieldstones
    Z0,Z1=1.5,5.5;m.quad([.55,-.30,Z1],[3.45,-.30,Z1],[3.45,-.30,Z0],[.55,-.30,Z0],(GLAZE,'#1e2e28'),seg=.6)
    for i,(x_,z_,r_) in enumerate(((.45,2.5,.42),(.38,3.2,.46),(.45,4.0,.44),(.62,4.7,.40),(3.5,2.4,.44),(3.58,3.1,.42),(3.52,3.8,.46),(3.42,4.6,.44),(3.05,5.25,.38),(2.55,5.45,.32))):rock(m,rg,x_,-.62,z_,r_,.86+.07*(i%3),r_*.92,mt,30+i,.12,12 if not lod else 6);m.solid(x_-.3,z_-.3,x_+.3,z_+.3,-1,.7)
    m.solid(-4.,-2.9,-.6,-1.7,-1,2.2);m.solid(-1.8,-4.9,3.4,-2.3,-1,3);m.floor(-3.9,-2.6,3.9,1.5,.95);return m
def bul(lod): # gate cut from one stone, its rounded lintel named 不老門, with a lime-and-stone wall either side
    m=Mesh(149,lod);w=1.62;h=2.25;g=(GRAN,'#dcd4c6');o=w/2+.30;a=sp(0,1,9)
    Q=[(-o,-.4),(-w/2,-.4),(-w/2,h-.16),(-w/2+.10,h),(w/2-.10,h),(w/2,h-.16),(w/2,-.4),(o,-.4),(o,h+.22)]+[(o-.22+.22*math.cos(t),h+.22+.20*math.sin(t)) for t in sp(.2,PI/2,5)]+[(-(o-.22+.22*math.cos(t)),h+.22+.20*math.sin(t)) for t in sp(PI/2,.2,5)]+[(-o,h+.22)]
    m.poly(Q,.34,g,.03);m.floor(-o,-.5,o,.5,.04);m.box(-o-.1,-.4,-.5,o+.1,.04,.5,(GRAN,GR),.02,.6,ax=0);[m.solid(s*(w/2+.15)-.17,-.2,s*(w/2+.15)+.17,.2,-1,3) for s in(1,-1)]
    m.push(0,h+.20,.172);runs(m,'不老門',0,0,.24);m.pop()
    for s in(1,-1):m.push(s*(o+2.55),0,0);gwall(m,5.1,1.95,0,m.rg);m.pop();m.push(s*w/2*.98,0,-.12,0);m.pop();m.box(s*(w/2-.02)-.03,.08,-.95,s*(w/2-.02)+.03,h-.2,-.16,(PLANK,'#7a4a30'),.008,.7,ax=1)
    return m
def pav_(lod,x0,z0,x1,z1,seed):return yard(seed,[(x0,z0,x1,z1)],[])
KIND={'juh':juh,'buy':buy,'jon':jon,'yhd':yhd,'seo':seo,'hui':hui,'che':che,'pye':pye,'chg':chg,'cwg':cwg,'nhj':nhj,'soy':soy,'tae':tae,'nsj':nsj,'chh':chh,'ary':ary,'eoh':eoh,'yeg':yeg,'gae':gae,'ste':ste,'eos':eos,'ter':ter,'bte':bte,'bup':bup,'hmp':hmp,'brg':brg,'pdy':pdy,'oam':oam,'bul':bul,
 'aep':lambda l:pond(l,141,rect(31.,23.5),lot=150),'wsp':lambda l:pond(l,142,rect(13.3,16.4),lot=70),'npp':lambda l:pond(l,144,rect(7,7),lot=22),'sqp':lambda l:pond(l,145,rect(9,9),lot=26),'rnp':lambda l:pond(l,150,circ(5.5),lot=20,isle=(0,0,1.6)),'sq2':lambda l:pond(l,151,rect(10,9),lot=30),
 'w10':lambda l:wall(l,10.),'w5':lambda l:wall(l,5.),'pg':pgate}
def ribbon(seed,P,cx,cz,w=1.15): # trodden paths, draped over the ground by the page
    m=Mesh(seed,0);rg=m.rg
    for L in P:
        q=np.array(L,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=max(2,int(d[-1]/.9));t=np.linspace(0,d[-1],n);C=np.c_[np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])]
        for _ in range(5):C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
        T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;N=np.c_[-T_[:,1],T_[:,0]];k=np.array([-1.35,-1,-.45,.45,1,1.35]);hh=[-.10,.028,.040,.040,.028,-.10];j=w*(1+.13*np.sin(t*.9+seed)+.09*np.sin(t*2.3));G=np.stack([np.stack([C[:,0]+N[:,0]*j*a-cx,np.full(n,h),C[:,1]+N[:,1]*j*a-cz],-1) for a,h in zip(k,hh)],1);m.grid(G,G[...,[0,2]]/2.2,(EARTH2,'#a89c86'),flip=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2])[1]<0)
    return m
PT={'gp1':((205,-180),[[(210,-76),(197,-106),(193,-116),(196,-124),(197,-144),(212,-160),(220,-169),(220,-181),(218,-188),(216,-197),(216,-207)],[(221,-236),(233,-248),(234,-290),(234,-331)]]),
 'gp2':((225,-430),[[(234,-329),(236,-350),(240,-404),(246,-418),(258,-436),(256,-448),(248,-454),(244,-466),(240,-478),(231,-486),(226,-492),(219,-497),(212,-496.5)],[(234,-329.8),(224,-329.4),(206,-331.5),(196,-334),(192.2,-341),(191.6,-352),(191.5,-364),(198,-369.5),(216,-370.5)],[(219,-497),(219.4,-507),(217.5,-521),(207,-530),(203,-540),(206,-561)],[(219,-497),(210,-490),(203,-478),(200,-475.5)],[(206,-561),(190,-567),(172,-570.5)]]),
 'gp3':((195,-680),[[(206,-561),(210,-593),(213,-637),(217,-689),(216,-705),(214.5,-737),(211,-757),(200,-766),(190.5,-770.5),(183.5,-764)],[(217,-689),(211,-688),(198,-683),(188,-678)],[(183.5,-764),(176,-767),(166,-771),(160.5,-772.6)],[(200,-766),(196.5,-776),(196.5,-787)],[(196.5,-787),(187,-790),(176,-790)],[(166,-771),(168.5,-776),(170,-780.5)]]),
 'gp4':((85,-600),[[(172,-570.5),(150,-580),(120,-592),(60,-611),(20,-619),(-8,-622)]])}
def onb(x,z): # Buyongji court without the pond
    return not(abs(x)<17.6 and abs(z)<15.1)
KIND.update({k:(lambda l,k=k:ribbon(int(k[2])+300,PT[k][1],*PT[k][0])) for k in PT})
KIND['gy1']=lambda l:yard(310,[(-23,-22.4,24,21.5)],[],onb)
KIND['gy2']=lambda l:yard(311,[(-38,-45,40,45)],[])
RAW={'gp1','gp2','gp3','gp4','gy1','gy2','ter','bte','bup','hmp','aep','wsp','npp','sqp','rnp','sq2','oam','brg'}
def build(kind='juh',lod=0):
    m=KIND[kind](lod)
    if kind in RAW:return m
    for i in range(len(m.c)):m.u[i],m.c[i]=lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in('hclump','rice','straw','lotuspad','lotus'):continue
        p,n,u,c,t=ar;u,c=lac(u,c);m.inst[i]=(pn+'_p',(p,n,u,c,t),M,o,cc)
    return m
