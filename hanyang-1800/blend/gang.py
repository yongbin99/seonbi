# The harbours on the Han River about 1800: boats, rafts, landings, ice stores, yards of salt, jars, firewood and timber. build(kind, lod). Boats: bow toward +z, y=0 is the water. Everything else: front toward +z, y=0 the ground.
# Recorded: the grain ship of the state (Gakseon dobon: bottom 57 feet long, 13 wide in the middle, 10 at the bow, 7.5 at the stern, 11 deep, two masts, three beams across, bow of level planks, little built on deck); strakes that overlap, wooden pegs, flat bottom, square stern leaning back, sculling oars at the stern, rectangular sails with battens; the great river boat of 19 by 3.5 metres, the small one of 13 to 15, sails of cotton dyed in ochre;
# the ice stores of wood with roof and walls of reeds, blocks of 45 by 30 by 20 cm; what each harbour sold.
# Guessed: the foot (31 cm), heights of masts and sails, rudder, anchor, every measure of the ferry, the fishing boat, the raft and the ice stores, and the look of all yards.
from oegwak import *
import oegwak as Oe,namdae as Nd,seobu as Se
WOOD=FINE;LOG,LOGD=(FINE,'#a08e74'),(FINE,'#86765e');ROPE=(MAT,'#a89062')
HU='#b0a591';HD='#827867';SAILC='#a87038'
def gr(m,P,U,mat,d): # surface whose normal looks along d
    P=np.asarray(P,float);n=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]);a,b=P.shape[0]//2,P.shape[1]//2;n=np.cross(P[min(a+1,P.shape[0]-1),b]-P[max(a-1,0),b],P[a,min(b+1,P.shape[1]-1)]-P[a,max(b-1,0)]);U=np.asarray(U,float)[...,::-1] if mat[0]==WOOD else U;m.grid(P,U,mat,flip=float(n@np.array(d,float))<0,cu=True)
class Hull: # flat bottom L long; half widths at stern, middle, bow; depth there; dr draught; fl flare of the sides; rs, rb how far the stern and the bow lean out
    def __init__(s,L,w,dp,dr,n,fl,rs,rb):s.L,s.w,s.dp,s.dr,s.n,s.fl,s.rs,s.rb=L,w,dp,dr,n,fl,rs,rb
    def q(s,v,t):a,b,c=v;return np.where(t<.5,b+(a-b)*np.abs(1-2*t)**2.1,b+(c-b)*np.abs(2*t-1)**2.1)
    def at(s,t,h,sg=1,o=0.): # point of the side at length t (0 stern, 1 bow) and height h (0 bottom, 1 top), o metres outward
        t=np.asarray(t,float);h=np.asarray(h,float);x=s.q(s.w,t)+s.fl*h**.85*(1-.25*np.abs(2*t-1)**3)+o;y=-s.dr+s.q(s.dp,t)*h;z=(t-.5)*s.L+s.rb*h*np.clip((t-.62)/.38,0,1)**2-s.rs*h*np.clip((.38-t)/.38,0,1)**2;return np.stack(np.broadcast_arrays(sg*x,y,z),-1)
    def hw(s,z,y): # half width inside at z, y
        t=np.clip(z/s.L+.5,0,1);h=np.clip((y+s.dr)/s.q(s.dp,t),0,1);return float(s.at(t,h)[0])-.07
    def top(s,t):return float(-s.dr+s.q(s.dp,np.asarray(float(t))))
def hull(m,H,deck,col=HU,beams=(.22,.5,.78),k=25,low=False,edge=False): # low: one steps aboard over the bow; edge: corner boards over the ends of the strakes
    if m.lod:k=9
    t=np.linspace(0,1,k);T=t[:,None];w=(WOOD,col);wd=(WOOD,HD);n=H.n if not m.lod else 2
    for sg in(1,-1):
        for i in range(n): # every strake laps over the one below it
            a,b=i/n,(i+1)/n;h=np.array([[a-(.0 if i==0 else .012),a-(.0 if i==0 else .012),(a+b)/2,b]]);o=np.array([[.0,.045,.034,.012]]);P=H.at(T,h,sg,o);U=np.stack([np.broadcast_to(P[...,2],P.shape[:2])+i*.77,np.broadcast_to(h*H.dp[1]+i*.31,P.shape[:2])],-1)/1.2;gr(m,P,U,(WOOD,m.rg.choice([col,'#a49884','#beb4a0','#968c7a'])),(sg,.0,0))
        h=np.array([[.02,.5,1.]]);P=H.at(T,h,sg,-.055);gr(m,P,np.stack([P[...,2],P[...,1]],-1)/1.2,wd,(-sg,0,0))
        P=np.stack([H.at(t,np.ones(k),sg,.075)+[0,.05,0],H.at(t,np.ones(k),sg,-.085)+[0,.05,0]],1);gr(m,P,np.stack([P[...,2],P[...,0]],-1)/1.2,w,(0,1,0));Q=np.stack([H.at(t,np.ones(k),sg,.075)+[0,.05,0],H.at(t,np.ones(k),sg,.075)-[0,.07,0]],1);gr(m,Q,np.stack([Q[...,2],Q[...,1]],-1)/1.2,w,(sg,0,0));Q=np.stack([H.at(t,np.ones(k),sg,-.085)+[0,.05,0],H.at(t,np.ones(k),sg,-.085)-[0,.07,0]],1);gr(m,Q,np.stack([Q[...,2],Q[...,1]],-1)/1.2,w,(-sg,0,0))
    B=np.stack([H.at(t,np.zeros(k),1),H.at(t,np.zeros(k),-1)],1);gr(m,B,np.stack([B[...,2],B[...,0]],-1)/1.2,wd,(0,-1,0))
    for e,d in((0.,-1),(1.,1)): # bow and stern of level planks
        nn=(7 if e else 5) if not m.lod else 1
        for i in range(nn):
            hh=np.array([i/nn,(i+.97)/nn]);R_=H.at(np.full(2,e),hh,1,.03);L_=H.at(np.full(2,e),hh,-1,.03);off=np.array([0,0,d*(.03+.012*(i%2))])
            P=np.stack([L_*(1-u)+R_*u+off for u in np.linspace(0,1,5)]);gr(m,P,np.stack([P[...,0],P[...,1]+i*.3],-1)/1.2,(WOOD,m.rg.choice([col,'#9e9280','#b9ae98'])),(0,.1,d))
        R_=H.at(np.full(2,e),np.array([0,1.]),1,-.03);L_=H.at(np.full(2,e),np.array([0,1.]),-1,-.03);P=np.stack([L_-[0,0,d*.05],R_-[0,0,d*.05]]);gr(m,P,np.stack([P[...,0],P[...,1]],-1)/1.2,wd,(0,0,-d))
        for s_ in(1,-1) if edge else():
            hh=np.linspace(0,1,7 if not m.lod else 2);f_=np.full(len(hh),e);g_=np.full(len(hh),e-(1 if e else -1)*.17/H.L);c=(WOOD,'#a2967f');C=H.at(f_,hh,s_,.06)+[0,0,d*.062];Z=[H.at(g_,hh,s_,0.),H.at(g_,hh,s_,.06),C,C-[s_*.17,0,0],C-[s_*.17,0,d*.06]]
            for A_,B_,nv in zip(Z,Z[1:],((0,0,-d),(s_,0,0),(0,0,d),(-s_,0,0))):P=np.stack([A_,B_],1);gr(m,P,np.stack([P[...,1],np.broadcast_to(np.array([0,.17]),P.shape[:2])+.3*e],-1)/1.2,c,nv)
        p=H.at(e,1.);m.box(-p[0]-.10,p[1]-.02,p[2]-.09,p[0]+.10,p[1]+.13,p[2]+.09,w,.012,.6,ax=0)
    if deck is not None: # planks to stand on, above the water
        tt=np.linspace(0,1,k);hd=(deck+H.dr)/H.q(H.dp,tt);W=H.at(tt,hd,1,-.03);z=W[:,2];W=W[:,0];nb=max(1,int(2*W.max()/.26)) if not m.lod else 1;y=deck
        for i in range(nb):a,b=i/nb*2-1,(i+.96)/nb*2-1;P=np.stack([np.stack([W*a,0*z+y,z],-1),np.stack([W*b,0*z+y,z],-1)],1);gr(m,P,np.stack([P[...,2]+i*.37,P[...,0]],-1)/1.2,(WOOD,m.rg.choice(['#d2c3a5','#c0b396','#b2a58a'])),(0,1,0))
        P=np.stack([np.stack([-W,0*z+y-.03,z],-1),np.stack([W,0*z+y-.03,z],-1)],1);gr(m,P,P[...,::2]/1.2,wd,(0,1,0))
        for a,b in zip(np.linspace(.02,.995,9)[:-1],np.linspace(.02,.995,9)[1:]):x=min(H.hw((a-.5)*H.L,deck),H.hw((b-.5)*H.L,deck));m.floor(-x,(a-.5)*H.L,x,(b-.5)*H.L,deck)
    for b in beams:p=H.at(b,1.);m.box(-p[0]-.26,p[1]-.10,p[2]-.11,p[0]+.26,p[1]+.10,p[2]+.11,(WOOD,'#958976'),.014,.7,ax=0)
    for a,b in zip(np.linspace(0,1,8)[:-1],np.linspace(0,1,8)[1:]):
        p,q=H.at(a,1.),H.at(b,1.);x=max(p[0],q[0])
        for sg in(1,-1):m.solid(min(sg*(x-.16),sg*(x+.06)),min(p[2],q[2]),max(sg*(x-.16),sg*(x+.06)),max(p[2],q[2]),-3,min(p[1],q[1])+.05)
    for e in(0.,1.):
        p=H.at(e,1.)
        if e and low:m.floor(-p[0],p[2]-.35,p[0],p[2]+.12,p[1]+.13)
        else:m.solid(-p[0],p[2]-.12,p[0],p[2]+.12,-3,p[1]+.1)
def mast(m,x,z,y,h,r=.13,rake=.03):m.tube([[x,y,z],[x,y+h*.5,z-rake*h*.5],[x,y+h,z-rake*h]],[r,r*.86,r*.5],(WOOD,'#c0a67d'),12);m.solid(x-r,z-r,x+r,z+r,-2,y+3);return lambda q:np.array([x,y+h*q,z-rake*h*q])
def sail(m,M,z0,y0,w,h,seed=0,a=.5): # rectangular sail on battens, a third of it before the mast, bellied by the wind; a: angle to the length of the boat
    n,k=(15,25) if not m.lod else(5,7);u=np.linspace(-.34,.66,n);v=np.linspace(0,1,k);A,V=np.meshgrid(u,v,indexing='ij');bl=.16*w*np.sin(np.clip((A+.34),0,1)*PI)*(.6+.5*np.sin(V*PI))-.035*np.abs(np.sin(V*PI*7));x=A*w;y=y0+V*h+.06*np.sin(A*5)*(1-V);ca,sa=math.cos(a),math.sin(a);p=M(.6);P=np.stack([p[0]+x*sa+(bl+.14)*ca,y,z0-.03*(y-y0)-x*ca+(bl+.14)*sa],-1);U=np.stack([x/1.1,y/1.1],-1);d=(ca,0,sa)
    c=(CLOTH,SAILC);gr(m,P+np.array(d)*(.13 if m.lod else 0),U,c,d);gr(m,P-np.array(d)*(.09 if m.lod else .02),U,(CLOTH,'#986432'),(-ca,0,-sa))
    for j in range(8 if not m.lod else 0):i=int(round(j/7*(k-1)));m.tube(P[:,i]+np.array(d)*(.09 if m.lod else .03),(.028 if j not in(0,7) else .05),(FINE,'#b89a62'),6)
    if not m.lod:
        for j in range(0,8):i=int(round(j/7*(k-1)));m.tube([P[-1,i],[p[0]*.3+P[-1,i][0]*.7,y0-.2+(P[-1,i][1]-y0)*.5,P[-1,i][2]-.5],[0,y0-.9,z0-w*.95]],.008,ROPE,4,cap=False)
        t=M(1.);m.tube([t,P[5,-1]],.014,ROPE,5)
def furled(m,M,z0,y,w): # the sail let down: folded between its battens, lying along the boat
    rg=m.rg
    for j in range(5):o=(j-2)*.085;L=w*rg.uniform(.94,1.0);z=np.linspace(-L*.36,L*.64,12 if not m.lod else 4);m.tube(np.c_[.26+o+.02*np.sin(z*3+j),y+.10+.07*(j%2)+.025*np.sin(z*5+j*2),z0-z],.075,(CLOTH,rg.choice([SAILC,'#986432','#b47c44'])),9);m.tube([[.26+o,y+.20+.05*(j%2),z0-L*.66],[.26+o,y+.20+.05*(j%2),z0+L*.38]],.024,(FINE,'#b89a62'),6)
    [m.tube(np.c_[.26+.27*np.cos(t),y+.14+.15*np.sin(t),0*t+z0+q] ,.012,ROPE,5,cap=False) for q in(-w*.4,0,w*.22) for t in(np.linspace(0,2*PI,13),)]
def oar(m,x,y,z,sg,L=6.,a=.42): # sculling oar over the stern quarter: loom and blade in two pieces, lashed
    p=np.array([x,y,z]);d=np.array([sg*.25,-math.sin(a),-math.cos(a)]);d/=np.linalg.norm(d);A=p-d*L*.40+[0,.10,0];m.tube([A,p+d*.3],[.045,.055],(WOOD,'#cab284'),8);F=frame(d);b=p+d*L*.6;c=(WOOD,'#b9a176');m.tube([p-d*.3+[0,.06,0],p+d*L*.25],[.05,.05],c,8)
    P=np.stack([[p+d*L*(.2+.4*v)+F[:,0]*s*(.05+.075*v) for v in np.linspace(0,1,5)] for s in(-1,0,1)]);P[1]+=F[:,1]*.03;gr(m,P,np.stack([P[...,2],P[...,0]],-1)/1.2,c,F[:,1]);gr(m,P-F[:,1]*.03,np.stack([P[...,2],P[...,0]],-1)/1.2,c,-F[:,1]);[m.tube(np.c_[np.cos(t)*.07,np.sin(t)*.07,0*t+.03*q]@F[:,[0,1,2]].T+p+d*(q*.09-.1),.010,ROPE,5,cap=False) for q in range(3) for t in(np.linspace(0,2*PI,11),)]
def rudder(m,H,w=.8,dn=1.1): # deep board through the stern, its head above the rail, a long tiller
    p=H.at(0.,1.);z=p[2]-.16;y0,y1=-H.dr-dn*.2,p[1]+.75;s=(H.rs/H.dp[0]);f=lambda y:z+(p[1]-y)*s*.85
    m.tube([[0,y1,f(y1)],[0,y0,f(y0)]],[.075,.09],(WOOD,'#978265'),9);P=np.array([[0,-H.dr+dn*.75,f(-H.dr+dn*.75)],[0,y0,f(y0)],[0,y0+.05,f(y0)-w],[0,-H.dr+dn*.70,f(-H.dr+dn*.7)-w*.8]])
    for sg in(1,-1):q=P+[sg*.035,0,0];gr(m,np.array([[q[0],q[1]],[q[3],q[2]]]),np.array([[[0,0],[0,1]],[[.7,0],[.7,1]]]),(WOOD,'#9e896c'),(sg,0,0))
    m.tube([[0,y1-.12,f(y1)-.1],[.05,y1+.02,f(y1)+1.0],[.08,y1+.02,f(y1)+2.0]],[.045,.04,.03],(WOOD,'#c0a67d'),8)
def anchor(m,x,y,z,a=0): # wooden anchor of two hooks with a stone lashed to it
    m.push(x,y,z,a);w=(WOOD,'#927f62');m.tube([[0,.10,-.8],[0,.12,.75]],.06,w,8);[m.tube([[0,.10,.72],[s*.22,.16,.40],[s*.36,.30,.02]],[.06,.05,.022],w,7) for s in(1,-1)];m.tube([[-.42,.16,-.55],[.42,.16,-.55]],.035,w,7);m.box(-.14,.14,-.25,.14,.34,.25,(GRAN,'#8c867a'),.05,.4);Mk.coil(m,.55,-.35,0,.24,6);m.pop()
def windl(m,x,y,z,w=1.0): # windlass for the anchor rope
    c=(WOOD,'#a6906e');[m.box(s*w/2-.05,y,z-.09,s*w/2+.05,y+.62,z+.09,c,.012,.5) for s in(1,-1)];m.tube([[-w/2-.18,y+.48,z],[w/2+.18,y+.48,z]],.085,c,10);[m.tube([[s*(w/2-.22),y+.48-.38*math.cos(b),z-.38*math.sin(b)],[s*(w/2-.22),y+.48+.38*math.cos(b),z+.38*math.sin(b)]],.022,c,6) for s in(1,-1) for b in(.4,.4+PI/2)];[m.tube(np.c_[0*t-.16+.03*q,y+.48+.1*np.cos(t),z+.1*np.sin(t)],.014,ROPE,5,cap=False) for q in range(8) for t in(np.linspace(0,2*PI,11),)] if not m.lod else 0;m.solid(-w/2-.1,z-.2,w/2+.1,z+.2,-2,y+.6)
def splits(m,x0,x1,z0,z1,y,h,seed=0,L=.62): # split wood in cords; the logs lie across (along x)
    rg=m.rg;c=['#c8ae88','#b0946c','#d8c09a','#98805e','#a88c68']
    if m.lod:m.box(x0,y,z0,x1,y+h,z1,(WOOD,'#ebc895'),0,.5,ax=0);m.solid(x0,z0,x1,z1,-3,y+h);return
    def lg(q):q.box(-.5,-.055,-.062,.5,.055,.062,(WOOD,'#ffffff'),.022,.6,ax=0)
    O=[];M=[];C=[];nx=max(1,round((x1-x0)/L));D=(x1-x0)/nx
    for i in range(nx):
        for zz in np.arange(z0+.07,z1-.05,.135):
            for yy in np.arange(y+.055,y+h,.118):
                if nx>2 and 0<i<nx-1 and yy<y+h-.24 and z0+.2<zz<z1-.2:continue
                O.append((x0+D*(i+.5)+rg.normal(0,.045),yy+rg.normal(0,.012),zz+rg.normal(0,.012)));M.append(rotm(rg.normal(0,.05),rg.uniform(0,6.28),rg.normal(0,.03))*np.array([D*.96,rg.uniform(.7,1.15),rg.uniform(.7,1.15)]));C.append(lin(rg.choice(c)))
    m.scatter(proto(lg,'gsplit'),np.array(M),np.array(O),tint=.14,cols=C);m.box(x0+.12,y,z0+.12,x1-.12,y+h-.10,z1-.12,(BEAM,'#3c3024'),0,1);m.solid(x0,z0,x1,z1,-3,y+h)
def brush(m,x,y,z,n,a=0.,s=1.): # bundles of pine twigs, tied
    rg=m.rg
    for i in range(n):
        o=np.array([x+(i%4)*.52*s,y+.24*s+(i//4)*.42*s,z+rg.normal(0,.05)]);m.push(*o,a+rg.normal(0,.10));c=rg.choice(['#5e5234','#66583a','#5a5a34']);m.tube([[0,0,-.70*s],[0,.01,-.3*s],[0,0,.1*s],[0,0,.72*s]],[.10*s,.13*s,.14*s,.11*s],(CLOTH,'#3e3626'),10 if not m.lod else 6)
        if not m.lod:
            tw=proto(lambda q:q.tube([[0,0,-.42],[.012,.018,-.05],[-.01,.03,.22],[.04,.07,.46]],[.009,.009,.007,.003],(CLOTH,'#ffffff'),4),'gtwig');O=[];M=[]
            for _ in range(64):b=rg.uniform(0,6.28);r=.21*s*rg.uniform(.35,1.05);O.append((r*math.cos(b),r*math.sin(b),rg.uniform(-.42,.42)*s));M.append(rotm(rg.normal(0,.13),rg.normal(0,.13),rg.uniform(0,6.28))*1.15*s)
            m.scatter(tw,np.array(M),np.array(O),tint=.22,cols=[lin(rg.choice(['#6a5636','#7c6844','#5c5a34','#8a7650','#54482e'])) for _ in O]);[m.tube(np.c_[np.cos(t)*.225*s,np.sin(t)*.225*s,0*t+q*s],.012,ROPE,5,cap=False) for q in(-.3,.25) for t in(np.linspace(0,2*PI,11),)]
        m.pop()
def jarp(q):q.lathe([(0,0),(.50,0),(.56,.02),(.86,.42),(1.0,.92),(.95,1.36),(.74,1.72),(.66,1.78),(.70,1.86),(.60,1.88),(.57,1.80),(0,1.76)],(GLAZE,'#ffffff'),22)
def lidp(q):q.lathe([(0,.20),(.12,.20),(.16,.14),(.62,.05),(.74,0),(.70,-.02),(0,-.01)][::-1],(GLAZE,'#ffffff'),18)
def jrows(m,x0,z0,y,nx,nz,r=.21,g=.50,op=(),paste='#b8705e'): # rows of tall jars: most covered, some open on what they hold
    rg=m.rg;O=[];M=[];C=[];L=[];LM=[]
    for i in range(nx):
        for j in range(nz):
            p=(x0+i*g+rg.normal(0,.018),y,z0+j*g+rg.normal(0,.018));s=r*rg.uniform(.92,1.06);O.append(p);M.append(rotm(rg.uniform(0,6))*s);C.append(lin(rg.choice(['#5a3a26','#4a2e1e','#6a4630','#523420','#3e2a1e'])))
            if (i,j) in op:m.lathe([(s*.58,1.80*s),(s*.3,1.83*s),(0,1.85*s)],(EARTH2,paste),14,p[0],y,p[2])
            else:L.append((p[0],y+1.88*s,p[2]));LM.append(rotm(rg.uniform(0,6))*s*1.05)
    if m.lod:m.box(x0-r,y,z0-r,x0+(nx-1)*g+r,y+1.8*r,z0+(nz-1)*g+r,(GLAZE,'#4e3424'),.05,.5)
    else:m.scatter(proto(jarp,'ghjar'),np.array(M),np.array(O),tint=.10,cols=C);L and m.scatter(proto(lidp,'ghlid'),np.array(LM),np.array(L),tint=.1,cols=[lin(rg.choice(['#6a4a34','#4a3022'])) for _ in L])
    m.solid(x0-r,z0-r,x0+(nx-1)*g+r,z0+(nz-1)*g+r,-3,y+1.9*r)
def sk(m,x,z,y,nx,nz,ny): # filled sacks; plain from afar
    if m.lod:
        for k in range(ny):m.box(x-.40+.05*k,y+.24*k,z-.24-.0*nz,x+.80*(nx-1)+.40-.05*k,y+.24*k+.235,z+.42*(nz-1)+.12-.05*k,(MAT,['#b39a66','#a68e5c','#bda472'][k%3]),.05,.6)
        m.solid(x-.4,z-.24,x+.8*(nx-1)+.4,z+.42*(nz-1)+.12,-3,y+.24*ny)
    else:Nd.Yu.sacks(m,x,z,y,nx,nz,ny,'#cdb684')
def bl(m,x,z,y,nx,nz,ny):
    if m.lod:k0=len(m.inst);Se.bales(m,x,z,y,nx,nz,ny);I=m.inst[k0:];del m.inst[k0:];P=np.concatenate([np.asarray(i[3]) for i in I]) if I else np.array([[x,y,z]]);a,b=P.min(0),P.max(0);m.box(a[0]-.35,y,a[2]-.20,b[0]+.35,b[1]+.2,b[2]+.20,(MAT,'#b39a66'),.05,.6)
    else:Se.bales(m,x,z,y,nx,nz,ny)
# ---- the boats
F0=.31
JOS=Hull(57*F0,(7.5*F0/2,13*F0/2,10*F0/2),(9.5*F0,11*F0,10*F0),1.05,7,.95,1.9,2.2)
def jos(lod): # grain ship of the state at the landing, sails down, half unloaded
    m=Mesh(2401,lod);H=JOS;y=.55;hull(m,H,y);A=mast(m,0,1.2,y,12.4,.17);B=mast(m,0,6.2,y,9.6,.14);furled(m,A,.2,H.top(.5)+.12,6.6);rudder(m,H,1.1,1.7);[oar(m,s*1.3,H.top(0)+.1,-9.6,s,8.) for s in(1,-1)];windl(m,-.5,y,7.3,1.3);anchor(m,-.2,H.top(1)+.02,9.2,.5)
    bl(m,-1.55,-6.3,y,4,5,3);bl(m,-1.55,-2.9,y,4,3,2);[bl(m,-1.6,2.6,y,2,4,1)];Mk.matg(m,.1,1.6,3.0,4.8,y)
    for i,(z,h) in enumerate(((9.55,1.78),(8.05,1.36),(7.35,.94))):x=H.hw(z-.35,h);z0=8.05 if i==0 else z-.70;m.box(x-.95,h-.06,z0,x-.05,h,z,(WOOD,'#c4b494'),.008,.6,ax=0);[m.box(q-.04,y,z-.62,q+.04,h-.06,z-.08,(WOOD,'#a49478'),.006,.6) for q in(x-.85,x-.18)];m.floor(x-1.0,z0,x+.12,z,h) # steps down from the rail
    return m
RIV=Hull(15.2,(.95,1.38,.80),(1.15,1.05,1.30),.42,4,.32,1.5,2.3)
def river(lod,seed,load,up):
    m=Mesh(seed,lod);H=RIV;y=.10;hull(m,H,y,beams=(.18,.40,.62,.84));A=mast(m,0,1.1,y,9.4,.115)
    if up:sail(m,A,1.1,1.7,4.6,7.0,a=.62)
    else:furled(m,A,.6,H.top(.5)+.10,4.6)
    rudder(m,H,.75,.9);oar(m,.8,H.top(0)+.08,-7.7,1,6.4);anchor(m,.0,H.top(1)-.3,7.6,.2)
    if load=='salt':sk(m,-.9,-4.2,y,3,8,3);sk(m,-.9,2.4,y,3,4,2)
    if load=='jar':jrows(m,-1.0,-4.6,y,5,9,.20,.49,((2,3),(3,6)));jrows(m,-.75,2.4,y,4,4,.20,.49)
    if load=='wood':splits(m,-1.55,1.55,-5.2,.2,.72,1.9);splits(m,-1.4,1.4,1.7,4.6,.72,1.4)
    return m
SMB=Hull(10.6,(.80,1.12,.62),(.95,.85,1.05),.32,4,.28,1.1,1.8)
def small(lod): # the lesser boat, drawn up on the sand
    m=Mesh(2408,lod);H=SMB;y=.02;hull(m,H,y,beams=(.2,.46,.8));A=mast(m,0,1.3,y,7.4,.095);furled(m,A,.6,H.top(.5)+.10,3.8);rudder(m,H,.6,.5);oar(m,.55,H.top(0)+.06,-5.2,1,5.2,.22);anchor(m,0,.04,3.6,.8);Go.basket(m,-.4,-2.2,.3,.34,y+.01);Go.basket(m,.35,-2.7,.28,.30,y+.01);return m
FER=Hull(10.2,(1.05,1.55,1.05),(.88,.78,.72),.34,3,.22,1.2,1.7)
def ferry(lod): # broad boat of the crossing: room for forty people, an ox, loads; two oars
    m=Mesh(2409,lod);H=FER;y=.10;hull(m,H,y,beams=(.12,),low=True);[oar(m,s*.75,H.top(0)+.08,-5.1,s,6.) for s in(1,-1)];m.tube([[1.30,.62,-2.6],[1.34,.66,3.4]],.028,(WOOD,'#d3b986'),7);Mk.coil(m,-.5,4.1,y,.22,6);return m
FIS=Hull(5.4,(.46,.66,.34),(.56,.48,.60),.18,3,.18,.6,1.0)
def fish(lod): # small boat of a river fisherman
    m=Mesh(2410,lod);hull(m,FIS,.05,beams=(.30,.72));oar(m,.35,.42,-2.7,1,3.6);Go.basket(m,.1,.9,.24,.26,.06);m.lathe([(0,.0),(.42,.0),(.36,.10),(.16,.17),(0,.18)],(CLOTH,'#7c7258'),14,-.05,.06,-.4,wob=.08);m.tube([[-.35,.10,-2.1],[-.38,.62,2.4]],.018,(FINE,'#b89a62'),6);return m
def raft(lod): # timber from the upper river: three lengths of logs, lashed, a scull at the head and at the tail
    m=Mesh(2411,lod);rg=m.rg;z=-10.6
    for s in range(3):
        L=6.6;n=11-s
        for i in range(n if not lod else n):
            r=rg.uniform(.125,.17);x=(i-(n-1)/2)*.345;m.tube([[x,.03,z+rg.uniform(-.2,.1)],[x+rg.normal(0,.02),.05,z+L*.5],[x,.03,z+L+rg.uniform(-.1,.2)]],[r,r*.95,r*.82],(WOOD,rg.choice(['#a88c6c','#b49676','#968062','#c0a484'])),9 if not lod else 5)
        for q in(.9,L-.9):m.tube([[-(n/2)*.345-.1,.21,z+q],[(n/2)*.345+.1,.21,z+q]],.062,(WOOD,'#9e7e5b'),8);[m.tube([[(i-(n-1)/2)*.345-.16,.10,z+q],[(i-(n-1)/2)*.345,.285,z+q],[(i-(n-1)/2)*.345+.16,.10,z+q]],.014,ROPE,5,cap=False) for i in range(n)] if not lod else 0
        m.floor(-n*.17,z,n*.17,z+L,.17);z+=L+.55
    for e,sg in((-10.4,-1),(10.6,1)):[m.tube([[q*.5,.1,e],[0,.95,e]],.045,(WOOD,'#9e7e5b'),7) for q in(1,-1)];m.tube([[.05,1.25,e-sg*2.6],[0,.98,e],[0,-.25,e+sg*3.2]],[.04,.05,.06],(WOOD,'#c0a67d'),8);m.box(-.12,-.38,min(e+sg*2.4,e+sg*3.9),.12,-.30,max(e+sg*2.4,e+sg*3.9),(WOOD,'#b29a72'),.02,.6,ax=2)
    Mk.matg(m,-1.1,1.0,-2.6,-.6,.20);Go.jar(m,-.7,-3.4,.42,.18);Mk.coil(m,.9,2.6,.18,.28,6);return m
# ---- landings
def gplank(lod,L=9.): # planks on trestles from the sand to the side of a boat. y=0 is the water; the sand rises toward +z
    m=Mesh(2412,lod);rg=m.rg
    for i,x in enumerate((-.32,.0,.32)):m.box(x-.15,.94,-L/2-.6,x+.15,1.0,L/2-1.2,(WOOD,['#a08a66','#8e7a5a','#ac9672'][i]),.008,.7,ax=2)
    for i,x in enumerate((-.32,.0,.32)):m.push(x,.98,L/2-1.25,0,.40);m.box(-.15,-.06,0,.15,.0,2.1,(WOOD,['#8e7a5a','#a08a66','#9a8462'][i]),.008,.7,ax=2);m.pop()
    for z in(-L/2+.6,-.6,L/2-1.5):
        for s in(1,-1):m.tube([[s*.62,-1.6,z+.05],[s*.40,1.05,z]],.05,LOG,7)
        m.tube([[-.62,.89,z],[.62,.89,z]],.045,LOG,7)
    m.floor(-.48,-L/2-.6,.48,L/2-1.2,1.0);[m.floor(-.48,L/2-1.2+.35*i,.48,L/2-1.2+.35*(i+1),.93-.14*i) for i in range(6)]
    for s in(1,-1):m.tube([[s*1.6,-.8,L/2-.4],[s*1.6+.05,1.35,L/2-.4]],.085,LOG,8);[m.tube(np.c_[s*1.6+.10*np.cos(t),.95+.03*q+0*t,L/2-.4+.10*np.sin(t)],.016,ROPE,5,cap=False) for q in range(4) for t in(np.linspace(0,2*PI,11),)];m.solid(s*1.6-.1,L/2-.5,s*1.6+.1,L/2-.3,-3,1.4)
    return m
def ramp(lod,L=13.,h=2.42): # long gangway from the sand up to the rail of a grain ship, on trestles, with laths across for the feet
    m=Mesh(2414,lod);n=26;Y=lambda z:h*(L/2-z)/L+.10
    a=math.atan2(h,L);m.push(0,Y(0),0,0,a);w=math.hypot(L,h)/2;[m.box(x-.15,-.07,-w,x+.15,0,w,(WOOD,c),.008,.7,ax=2) for x,c in((-.48,'#a08a66'),(-.16,'#8e7a5a'),(.16,'#ac9672'),(.48,'#988260'))];[m.box(-.6,0,z-.025,.6,.028,z+.025,(WOOD,'#9e866c'),.006,.6,ax=0) for z in np.arange(-w+.3,w,.62)] if not lod else 0;m.pop()
    for z in(-L*.42,-L*.18,L*.06,L*.26):
        for s in(1,-1):m.tube([[s*.95,-1.7,z+.05],[s*.55,Y(z),z]],.055,LOG,7)
        m.tube([[-.85,Y(z)-.12,z],[.85,Y(z)-.12,z]],.05,LOG,7)
    for i in range(n):z=-L/2+L*i/n;m.floor(-.64,z,.64,z+L/n,Y(z+L/n/2))
    return m
def nets(lod): # nets and floats of gourds drying on poles, baskets
    m=Mesh(2413,lod);rg=m.rg
    for x in(-2.4,0,2.4):[m.tube([[x,-.3,s*.55],[x,1.95,-s*.05]],.036,LOG,7) for s in(1,-1)];m.solid(x-.1,-.5,x+.1,.5,-1,1.9)
    m.tube([[-2.7,1.88,0],[2.7,1.88,0]],.032,LOG,7);n,k=(36,9) if not lod else(9,4);X,V=np.meshgrid(np.linspace(-2.4,2.4,n),np.linspace(0,1,k),indexing='ij')
    for s in(1,-1):P=np.stack([X,1.92-1.45*V-.10*np.abs(np.sin(X*2.1))*V,s*(.03+.22*V+.05*np.sin(X*6)*V)],-1);gr(m,P,np.stack([X,V],-1)*2,(CLOTH,'#6e6448'),(0,.2,s));gr(m,P-[0,0,s*.01],np.stack([X,V],-1)*2,(CLOTH,'#5e563e'),(0,-.2,-s))
    [m.lathe([(0,0),(.07,.03),(.09,.10),(.05,.18),(.035,.24),(0,.26)],(FINE,'#c8a868'),10,x,.36+.05*rg.random(),.30) for x in np.arange(-2.2,2.3,.44)] if not lod else 0;Go.basket(m,1.6,1.0,.34,.38,0);Go.basket(m,-1.2,1.1,.30,.32,0);return m
# ---- yards and stores
def shed(m,w,d,h,R,back=True,col='#a8905e'): # posts, a straw roof, mats at the back
    n=max(2,round(w/2.6)+1)
    for x in np.linspace(-w/2,w/2,n):
        for z in(-d/2,d/2):m.tube([[x,-.4,z],[x,h+.1,z]],.075,LOG,9);m.solid(x-.1,z-.1,x+.1,z+.1,-1,h)
    [m.tube([[-w/2-.2,h,z],[w/2+.2,h,z]],.07,LOG,8) for z in(-d/2,d/2)];[m.tube([[x,h+.08,-d/2-.1],[x,h+.08,d/2+.1]],.07,LOG,8) for x in np.linspace(-w/2,w/2,n)];Nd.thatch(m,w,d,h+.02,R,ov=.7,col=col)
    if back:m.box(-w/2,.0,-d/2-.03,w/2,h-.15,-d/2+.03,(MAT,'#b09a68'),.006 if not m.lod else 0,.6);m.solid(-w/2,-d/2-.06,w/2,-d/2+.06,-1,h);[(m.box(s*w/2-.03,.0,-d/2,s*w/2+.03,h-.2,d/2-.9,(MAT,'#a8925e'),.006 if not m.lod else 0,.6),m.solid(s*w/2-.06,-d/2,s*w/2+.06,d/2-.9,-1,h)) for s in(1,-1)]
SALT=(EARTH2,[4.6,4.6,4.5])
def salt(lod): # salt store: the heap behind boards, sacks filled by the box
    m=Mesh(2420,lod);shed(m,7.8,4.6,2.45,1.75);w=(WOOD,'#a6906e');[m.box(-3.5,.18*i,-.10,1.2,.18*i+.165,-.05,w,.008,.6,ax=0) for i in range(5)];[m.box(x-.05,-.2,-.05,x+.05,1.0,.03,w,.01,.5) for x in(-3.45,-1.1,1.15)];m.box(1.15,0,-2.2,1.2,.9,-.05,w,.008,.6,ax=2);m.solid(-3.6,-2.3,1.25,.05,-1,1.0)
    heap(m,-1.15,-1.15,2.25,1.05,1.25,SALT,.0,.05,False);sk(m,2.0,-1.7,0,3,2,3);sk(m,2.0,-.4,0,3,1,2);[Se.osack(m,*q,.28,.45,SALT) if not lod else m.box(q[0]-.25,0,q[1]-.25,q[0]+.25,.45,q[1]+.25,(MAT,'#c8ac70'),.08,.4) for q in((.2,.9),(.95,1.15))];Mk.meas(m,-.7,1.0,None,0,.2) if 0 else None;Mk.matg(m,-2.9,-.6,.45,2.0);heap(m,-1.8,1.2,.62,.45,.26,SALT,.02,.04,False);Mk.ki(m,-.75,1.75,.02,None,.6);[m.tube([[3.3,.0,1.2+.2*i],[3.75,1.7,1.0+.2*i]],.018,(FINE,'#b09468'),6) for i in range(3)];return m
def jary(lod): # yard of salted shrimp and fish: rows of jars, a few open, baskets, the measuring ladle
    m=Mesh(2421,lod);jrows(m,-3.6,-1.9,0,8,5,.24,.56,((1,4),(2,4),(6,3)));jrows(m,1.6,-1.9,0,5,5,.24,.56,((0,4),(3,4)),'#a88a6a');Mk.matg(m,-3.4,-1.2,1.1,2.5);Mk.tabl(m,.6,2.6,1.4,2.2,.55);[m.lathe([(.05,0),(.09,.01),(.15,.08),(.14,.08),(0,.05)],(GLAZE,'#d8dcd4'),12,.9+.42*i,.56,1.8) for i in range(4)];Go.basket(m,-2.8,1.7,.32,.26,.02,(EARTH2,'#c08a70'));Go.basket(m,-1.9,1.9,.30,.24,.02,(EARTH2,'#b8907a'));return m
def wood_(lod): # firewood dealer: cords taller than a man, bundles of pine twigs, a chopping block
    m=Mesh(2422,lod);splits(m,-4.6,-2.1,-2.4,2.2,0,1.85);splits(m,-1.2,1.3,-2.4,1.0,0,1.65);brush(m,2.4,0,-1.5,12);brush(m,2.4,0,.3,8);m.solid(2.1,-2.3,4.3,1.2,-1,1.3);m.lathe([(0,.42),(.27,.42),(.30,.38),(.32,0),(0,0)][::-1],(WOOD,'#c09765'),14,.3,0,2.1);m.push(.42,.40,2.1,.3,0,.5);m.tube([[0,0,0],[0,.72,0]],.022,(WOOD,'#d3b27d'),7);m.box(-.10,-.03,-.03,.13,.05,.03,(BRONZE,'#55585a'),.01);m.pop()
    bits(m,'gchip',(WOOD,'#f0ca90'),70,lambda r:(r.normal(.3,.8),.02,r.normal(2.2,.5)),.06);return m
def timb(lod): # timber yard: trunks from Gangwon in stacks, a squared beam on trestles under the frame saw
    m=Mesh(2423,lod);rg=m.rg
    def st(x,z,n,L,r):
        for j in range(3):
            for i in range(n-j):zz=z+(i-(n-1-j)/2)*2*r*1.02;q=rg.uniform(.86,1.04)*r;a=rg.normal(0,.1);m.tube([[x-L/2+a,r+j*r*1.75,zz],[x+L/2+a,r+j*r*1.75,zz]],[q,q*.86],(WOOD,rg.choice(['#b89a74','#c4a680','#a08664','#ccb088'])),12 if not lod else 6)
        m.solid(x-L/2,z-n*r,x+L/2,z+n*r,-1,r*6)
    st(-1.8,-2.6,6,6.4,.21);st(4.4,-2.5,5,5.2,.18);y=.95;m.box(-3.4,y,1.25,2.8,y+.34,1.62,(WOOD,'#f0ca95'),.01,.8,ax=0)
    for x in(-2.4,1.8):[m.tube([[x+s*.35,-.05,1.45+q*.42],[x,y,1.45+q*.2]],.05,LOG,7) for s in(1,-1) for q in(1,-1)];m.box(x-.12,y-.10,1.1,x+.12,y,1.78,(WOOD,'#a6906e'),.01,.5)
    m.solid(-3.4,1.1,2.8,1.8,-1,y+.3);m.push(-.4,y+.2,1.44,0,0,.15);c=(WOOD,'#caa66e');[m.tube([[-.45*s,-.75,0],[-.45*s,.85,0]],.026,c,7) for s in(1,-1)];m.tube([[-.45,.05,0],[.45,.05,0]],.022,c,7);m.box(-.44,-.70,-.003,.44,-.62,.003,(BRONZE,'#8a8c8c'),0,.6);m.tube([[-.45,.8,0],[.45,.8,0]],.010,ROPE,5);m.pop()
    st(5.0,1.6,4,3.6,.15);bits(m,'gchip',(WOOD,'#fad39a'),110,lambda r:(r.normal(-.4,1.4),.02,r.normal(1.5,.5)),.05);return m
def shell(lod): # burnt oyster shells for lime: heap of shells, the lime sieved, jars of the potters beside it
    m=Mesh(2424,lod);heap(m,-1.9,-.6,1.4,1.1,.85,(GRAN,'#cfc8b8'),.03,.09);heap(m,.7,-.4,.8,.65,.42,(EARTH2,[4.4,4.3,4.0]),.02,.03);bits(m,'gshell',(GRAN,'#d8d2c4'),260,lambda r:(lambda a,q:(-1.9+1.5*q*math.sin(a),max(.02,.80*(1-q*q)),-.6+1.2*q*math.cos(a)))(r.uniform(0,6.28),r.random()**.6),.10);jrows(m,2.2,-1.1,0,4,3,.30,.70,((1,2),),'#2a2420');Mk.ki(m,.2,.9,.03,None,.4);return m
ICE=(GLAZE,'#c4dce2')
def icep(q):q.box(-.225,-.10,-.15,.225,.10,.15,(GLAZE,'#ffffff'),.018,.3)
def ices(m,x0,z0,y,nx,nz,ny,holes=.0):
    rg=m.rg
    if m.lod:m.box(x0,y,z0,x0+nx*.47,y+ny*.215,z0+nz*.32,ICE,.02,.5);return
    O=[];M=[]
    for i in range(nx):
        for j in range(nz):
            for k in range(ny):
                if 0<i<nx-1 and 0<j<nz-1 and k<ny-1:continue
                if k==ny-1 and rg.random()<holes:continue
                O.append((x0+(i+.5)*.47+rg.normal(0,.008),y+.10+k*.212,z0+(j+.5)*.32+rg.normal(0,.008)));M.append(rotm(rg.normal(0,.03))*rg.uniform(.96,1.02))
    m.scatter(proto(icep,'gice'),np.array(M),np.array(O),tint=.06,cols=[lin(rg.choice(['#c4dce2','#d4e6ea','#b4d0d8'])) for _ in O])
def icehouse(lod): # one of the ice stores: heavy posts, earth heaped against the boards, a deep roof of reeds almost to the ground, a dark room of ice in straw
    m=Mesh(2430,lod);rg=m.rg;W,D_,h=13.6,7.4,2.35
    for x in np.linspace(-W/2,W/2,6):
        for z in(-D_/2,D_/2):m.tube([[x,-.4,z],[x,h+.1,z]],.13,LOG,9)
    [m.tube([[-W/2-.2,h,z],[W/2+.2,h,z]],.11,LOG,8) for z in(-D_/2,D_/2)];[m.tube([[x,h+.1,-D_/2],[x,h+.1,D_/2]],.11,LOG,8) for x in np.linspace(-W/2,W/2,6)]
    pl=(WOOD,'#927d60')
    def wl(a,b,n0,n1,ea=0.,eb=0.): # boards inside, bank of earth and turf outside; a, b ends (x,z), n outward
        A=np.array(a,float);B=np.array(b,float);L=np.linalg.norm(B-A);u=(B-A)/L;N=np.array([n0,n1],float);k=max(2,int(L/.8));T=np.linspace(0,1,k+1)
        for j in range(9):q=[A+u*0-N*.05,B-N*.05];m.box(min(q[0][0],q[1][0])-.03*(n1!=0)*0-(.03 if n0 else 0),j*.26,min(q[0][1],q[1][1])-(.03 if n1 else 0),max(q[0][0],q[1][0])+(.03 if n0 else 0),j*.26+.25,max(q[0][1],q[1][1])+(.03 if n1 else 0),pl,.006 if not lod else 0,.8,ax=0 if n1 else 2)
        C0,C1=A-u*ea,B+u*eb;pr=[(.05,1.55),(.30,1.52),(.75,1.15),(1.35,.45),(1.8,-.12)];P=np.stack([np.stack([(C0+(C1-C0)*t)[0]+N[0]*o,y+(.05*np.sin(t*L*1.7+o*3)),(C0+(C1-C0)*t)[1]+N[1]*o]) for t in T for o,y in pr]).reshape(k+1,5,3);gr(m,P,np.stack([np.tile(T[:,None]*L,(1,5)),np.tile(np.array([p[0] for p in pr])[None],(k+1,1))],-1)/1.6,(EARTH2,'#7c7448'),(n0,.8,n1))
        for e in(C0,C1):Q=np.stack([[e[0]+N[0]*o,y,e[1]+N[1]*o] for o,y in pr]+[]);Q2=Q.copy();Q2[:,1]=-.2;s=1 if e is C1 else -1;gr(m,np.stack([Q,Q2]),np.stack([Q[:,[0,1]]+Q[:,[2,1]]]*2)/1.6,(EARTH2,'#6e6440'),(u[0]*s,0,u[1]*s))
        m.solid(min(A[0],B[0])-(1.2 if n0<0 else .1),min(A[1],B[1])-(1.2 if n1<0 else .1),max(A[0],B[0])+(1.2 if n0>0 else .1),max(A[1],B[1])+(1.2 if n1>0 else .1),-1,h)
    wl((-W/2,-D_/2),(W/2,-D_/2),0,-1,.9,.9);wl((-W/2,-D_/2),(-W/2,D_/2),-1,0);wl((W/2,-D_/2),(W/2,D_/2),1,0);wl((-W/2,D_/2),(-1.0,D_/2),0,1,.9,0);wl((1.0,D_/2),(W/2,D_/2),0,1,0,.9)
    [m.box(s*1.0-.09,0,D_/2-.12,s*1.0+.09,h,D_/2+.12,(WOOD,'#7f6c54'),.012,.6) for s in(1,-1)];m.box(-1.1,h-.22,D_/2-.12,1.1,h,D_/2+.12,(WOOD,'#7f6c54'),.012,.6,ax=0);[(m.push(s*.98,.03,D_/2+.10,-s*2.0),m.box(0 if s<0 else -.95,0,-.03,.95 if s<0 else 0,h-.27,.03,(WOOD,'#9e866c'),.008,.6),m.pop()) for s in(1,-1)]
    Nd.thatch(m,W,D_,h-.05,3.5,ov=1.15,col='#9c8a5e');m.box(-W/2,-.05,-D_/2,W/2,.02,D_/2,(EARTH2,'#5a5040'),0,1);m.floor(-W/2,-D_/2,W/2,D_/2,.02)
    for x0,nx in((-6.4,10),(1.7,10)):ices(m,x0,-3.3,.12,nx,19,8,.25);m.solid(x0,-3.3,x0+nx*.47,2.8,-1,1.9)
    ices(m,-1.6,-3.3,.12,6,5,6,.3);m.solid(-1.6,-3.3,1.3,-1.7,-1,1.4)
    for _ in range(0 if lod else 26):x,z=rg.uniform(-6.2,6.2),rg.uniform(-3.2,2.8);y=1.86 if abs(x)>1.8 else .04;m.scatter(proto(Nd.straw3,'straw3'),np.array([rotm(rg.uniform(0,6),rg.normal(0,.2))*1.2 for _ in range(9)]),np.array([(x+rg.normal(0,.35),y,z+rg.normal(0,.35)) for _ in range(9)]),tint=.2,cols=[lin('#b89c62')]*9)
    m.lamps.append((0,1.9,0,.35)) if 0 else None;return m
def iceload(lod): # blocks brought out, on straw under mats, tongs and carrying frames, the tally on a board
    m=Mesh(2431,lod);Mk.matg(m,-2.0,2.0,-1.1,1.2);ices(m,-1.7,-.9,.03,4,4,3,.3);ices(m,.5,-.6,.03,3,3,2,.3);m.solid(-1.7,-.9,.2,.4,-1,.7);m.solid(.5,-.6,1.9,.4,-1,.5);m.box(-1.75,.68,-.95,-.6,.71,.45,(MAT,'#b89c62'),.01,.4) if not lod else 0
    m.push(2.5,0,-.2,-.6);[m.tube([[s*.26,.0,.05],[s*.17,1.25,-.30]],.026,(WOOD,'#c0a676'),7) for s in(1,-1)];[m.tube([[-.24+.02*i,.2+.33*i,.0-.09*i],[.24-.02*i,.2+.33*i,.0-.09*i]],.016,(WOOD,'#c0a676'),6) for i in range(4)];[m.tube([[s*.23,.38,-.05],[s*.20,.46,.50]],.022,(WOOD,'#c0a676'),6) for s in(1,-1)];m.tube([[0,.0,-.95],[0,1.0,-.25]],.02,(WOOD,'#d3b986'),6);m.pop();return m
KIND=dict(jos=jos,rsa=lambda l:river(l,2402,'salt',0),rja=lambda l:river(l,2403,'jar',0),rwo=lambda l:river(l,2404,'wood',0),rup=lambda l:river(l,2405,'salt',1),sma=small,fer=ferry,fsh=fish,raf=raft,gpk=gplank,rmp=ramp,net=nets,slt=salt,jry=jary,fwd=wood_,tim=timb,shl=shell,ich=icehouse,icl=iceload)
OWN=set(KIND);RAW=set(KIND);DULL=set();SHR=set();KEEP=Oe.KEEP+('gsplit','gtwig','ghjar','ghlid','gchip','gshell','gice')
def build(kind='jos',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod);seen=set()
        for c in m.c+[q[1][3] for q in m.inst if q[0] in('gsplit','gtwig','gchip')]:
            if id(c) in seen:continue
            seen.add(id(c));c=np.asarray(c);k=c[:,3]==FINE;c[k,:3]*=(.95,1.32,1.85) # new and weathered wood: the grain picture alone is too orange
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
