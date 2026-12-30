import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Procedural tileable materials -> jongno/tex/albedo.jpg, normal.jpg (8x4 atlas of 512 px layers; normal.b = AO, or alpha for foliage)
import numpy as np,sys
from scipy import ndimage as ndi
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ProcessPoolExecutor
S=512
Y,X=np.mgrid[0:S,0:S]/S
def fn(seed,beta=1.8,lo=1,hi=200,ax=1,ay=1):
    r=np.random.default_rng(seed);f=np.fft.fft2(r.standard_normal((S,S)))
    ky,kx=np.meshgrid(np.fft.fftfreq(S)*S*ay,np.fft.fftfreq(S)*S*ax,indexing='ij');k=np.hypot(kx,ky);k[0,0]=1
    a=k**(-beta)*(k>=lo)*(k<=hi);n=np.fft.ifft2(f*a).real;n-=n.mean();return n/n.std()
mix=lambda a,b,t:a*(1-t)+b*t
st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def rgb(c): return np.array(c,float)/255
def col(c1,c2,t): t=np.clip(t,0,1)[...,None];return rgb(c1)*(1-t)+rgb(c2)*t
def nrm(h,k): # h in pixels
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k
    l=np.sqrt(dx*dx+dy*dy+1);return -dx/l,-dy/l   # +y = down image
def ao(h,s=6,k=1.): return np.clip(1-k*np.clip(ndi.gaussian_filter(h,s,mode='wrap')-h,0,None)/ (h.std()*3+1e-6),0.25,1)
def out(a,h,k=1.,b=None,aok=1.):
    nx,ny=nrm(h,k);return np.clip(a,0,1),np.dstack([nx*.5+.5,ny*.5+.5,ao(h,6,aok) if b is None else b])
def voro(n,seed,jit=.8,sx=1,rows=None):
    r=np.random.default_rng(seed);ny=n if rows is None else rows
    gy,gx=np.mgrid[0:ny,0:n];px=(gx+.5+(r.random((ny,n))-.5)*jit+ (gy%2)*.5)/n;py=(gy+.5+(r.random((ny,n))-.5)*jit)/ny
    p=np.c_[px.ravel()%1,py.ravel()];ids=np.arange(len(p));P=np.concatenate([p+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);I=np.tile(ids,9)
    from scipy.spatial import cKDTree
    asp=n/ny;q=np.c_[X.ravel(),Y.ravel()/asp*1.0*sx];t=cKDTree(P*[1,1/asp*sx]);d,i=t.query(q,k=2)
    return d[:,0].reshape(S,S),d[:,1].reshape(S,S),I[i[:,0]].reshape(S,S)
def blocks(rows,seed,wmin,wmax,joint=.006,jit=.0):
    # coursed masonry, periodic. returns joint distance(0..), id
    r=np.random.default_rng(seed);hs=r.uniform(.75,1.25,rows);hs/=hs.sum();y0=np.r_[0,np.cumsum(hs)]
    D=np.zeros((S,S));I=np.zeros((S,S),int);c=0;wob=fn(seed+1,2.2)*.004*(1+jit*4)
    yy=(Y+wob)%1;xx0=(X+np.roll(wob,77,0))%1
    for j in range(rows):
        m=(yy>=y0[j])&(yy<y0[j+1]);n=max(1,int(round(1/r.uniform(wmin,wmax))));ws=r.uniform(.7,1.3,n);ws/=ws.sum();e=np.r_[0,np.cumsum(ws)];off=r.random()
        xx=(xx0+off)%1;k=np.clip(np.searchsorted(e,xx,side='right')-1,0,n-1)
        dx=np.minimum(xx-e[k],e[k+1]-xx);dy=np.minimum(yy-y0[j],y0[j+1]-yy);D[m]=np.minimum(dx,dy)[m];I[m]=(k+c)[m];c+=n
    return D,I
def ivar(I,seed): return np.random.default_rng(seed).random(I.max()+1)[I]
def L0(): # packed earth
    n=fn(1,1.6);f=fn(2,.9,10);d0,d1,i=voro(26,5);peb=np.clip(1-d0*70,0,1)*(ivar(i,3)>.72)
    a=col((142,118,88),(176,152,118),.5+.2*n+.10*f);a=mix(a,col((120,112,100),(170,162,150),ivar(i,4)),peb[...,None]*.8);return out(a,n*2+f*.7+peb*6,.55)
def L1():
    n=fn(3,1.3);f=fn(4,.5,20,250,1,.35);a=col((74,86,38),(136,136,70),.5+.24*n+.16*f);a=mix(a,rgb((150,132,92)),(st(1.1,2.2,fn(5,1.8))*.7)[...,None]);return out(a,f*1.4+n*2,.5)
def L2():
    n=fn(6,1.4);f=fn(7,.4,30,250,1,.3);g=fn(8,.4,30,250,.3,1);a=col((74,60,38),(128,98,58),.5+.2*n+.2*np.maximum(f,g)*.8);a=mix(a,rgb((70,84,40)),(st(.6,1.8,fn(9,1.7))*.6)[...,None]);return out(a,np.maximum(f,g)*1.6+n*2,.55)
def L3():
    n=fn(10,1.9);r=1-np.abs(fn(11,1.7));f=fn(12,.7,20);cr=st(.90,1.,1-np.abs(fn(13,2.0))*1.1)
    s=fn(14,1.5,2,60,1.5,.7);a=col((150,144,134),(206,198,184),.5+.22*n+.09*f+.13*s);a*=(1-.4*cr)[...,None];a=mix(a,rgb((92,96,80)),(st(.7,2,fn(15,1.6))*.4)[...,None]);return out(a,n*9+r*2.5+f*.8-cr*7,.55)
def L4():
    n=fn(16,1.6);f=fn(17,.4,40);a=col((190,172,136),(220,204,170),.5+.2*n+.12*f);return out(a,n*2+f*.5,.5)
def L5(): # cultivated ridges
    w=np.sin(Y*2*np.pi*8+fn(18,2.4)*.25);n=fn(19,1.3);gr=st(.1,.9,w)*st(-.6,.8,fn(20,.7,16,120));a=col((104,82,54),(142,116,80),.5+.2*n+.2*w);a=mix(a,col((66,96,34),(122,146,60),.5+.3*fn(21,.6,20)),(gr*.95)[...,None]);return out(a,w*5+gr*4+n,.5)
def giwa(): # u across tile rows (8), v down slope (8 courses)
    u=(X*8)%1;v=(Y*8)%1;ci=(X*8).astype(int);ri=(Y*8).astype(int);r=np.random.default_rng(5);t=r.random((8,8))
    c=np.abs(u-.5);conv=c<.24;hc=np.sqrt(np.clip(.24**2-c**2,0,None))/.24;e=np.where(c>.24,(c-.24)/.26,0);hf=.35*e**2
    vv=(v+.5*(~conv))%1;lip=vv
    h=np.where(conv,1.0+hc*1.1,0+hf*.6)*14+lip*3.2
    n=fn(22,1.3);id_=t[ri,ci];rj=((Y*8+.5).astype(int))%8;id2=np.random.default_rng(6).random((8,8))[rj,ci];q=np.where(conv,id_,id2)
    sh=np.where(conv,.55+.45*hc,.42+.3*e);edge=st(.0,.09,lip)*.35+.65
    a=col((62,64,66),(104,106,106),.5+(q-.5)*.75+.14*n)*(sh*edge)[...,None]*1.25
    li=st(1.0,2.2,fn(23,1.4)+.4*(~conv));a=mix(a,rgb((112,116,96)),(li*.45)[...,None]);return out(a,h,.75,aok=1.3)
def L7(): # thatch: fibres run down (v)
    f=fn(24,.75,4,256,.055,1);f2=fn(25,.7,4,256,.12,1);n=fn(26,1.8);c=((Y*3+fn(27,2.0)*.035)%1);s=st(0,.12,c)
    a=col((112,96,68),(196,172,122),.46+.2*f+.12*f2+.14*n);a*=(.62+.38*s)[...,None];return out(a,f*2.4+f2*1.5+s*5+n*2,.6)
def woodg(seed,c1,c2,k=1.,planks=0): # grain along u
    f=fn(seed,1.0,2,256,*((1,.05) if planks else (.05,1)));g=fn(seed+1,1.8,1,40,*((1,.12) if planks else (.12,1)));rg=np.sin(g*7);a=.5+.17*f+.12*rg;h=f*1.2+rg*.7
    if planks:
        p=(Y*planks)%1;i=(Y*planks).astype(int);j=np.minimum(p,1-p);jt=st(0,.03,j);id_=np.random.default_rng(seed).random(planks)[i];a=a+(id_-.5)*.5;A=col(c1,c2,a)*(.35+.65*jt)[...,None];return out(A,h*.6+jt*7,.6*k)
    cr=st(1.5,2.4,fn(seed+2,1.0,3,200,.03,1));A=col(c1,c2,a)*(1-.45*cr)[...,None];return out(A,h-cr*5,.5*k)
def L10():
    n=fn(40,1.9);f=fn(41,.8,20);st_=st(.8,2.2,fn(42,1.8,1,100,1,.4));a=col((214,206,188),(238,232,218),.5+.2*n+.06*f);a=mix(a,rgb((178,160,130)),(st_*.35)[...,None]);return out(a,n+f*.4,.35)
def L11():
    n=fn(43,1.6);f=fn(44,.6,20,256,.4,1);f2=fn(45,.6,20,256,1,.4);cr=st(.94,1.,1-np.abs(fn(46,1.6,3))*1.2);a=col((150,114,74),(190,154,108),.5+.2*n+.09*(f+f2));a*=(1-.35*cr)[...,None];return out(a,n*2+(f+f2)*.7-cr*4,.5)
def stone(D,I,seed,c1,c2,j=.012,rd=.03,mort=(112,98,76),rough=1.,bul=8):
    v=ivar(I,seed);n=fn(seed,1.5);f=fn(seed+1,.6,24);e=st(j*.4,j,D);b=st(j*.5,rd,D);a=col(c1,c2,.15+v*.6+.12*n+.10*f);a=mix(rgb(mort)*(.85+.1*n[...,None]),a*(.75+.25*b)[...,None],e[...,None])
    a=mix(a,rgb((96,100,78)),(st(1.1,2.4,fn(seed+2,1.6))*.3)[...,None]);return out(a,b*bul+(n*1.4+f*.8)*rough*e+ivar(I,seed+5)*2.4*e,.6)
def L12(): D,I=blocks(6,50,.28,.5);return stone(D,I,51,(168,160,146),(208,200,186),.006,.018,(120,112,98),.5,5)
def L13():
    d0,d1,i=voro(6,55,.85,1.0,8);D=(d1-d0)*.6;return stone(D,i,56,(122,108,88),(186,170,146),.034,.075,(150,122,84),1.2,13)
def L14(): D,I=blocks(7,60,.13,.2,jit=.3);return stone(D,I,61,(150,142,126),(204,194,174),.006,.022,(84,78,66),1.1,8)
def L15():
    d0,d1,i=voro(9,65,.8,1.0,13);D=(d1-d0)*.6;return stone(D,i,66,(116,104,86),(176,160,136),.012,.036,(70,62,50),1.2,10)
def lattice(kind):
    im=Image.new('L',(S*2,S*2),0);d=ImageDraw.Draw(im);Q=S*2;t=15
    fr=54;lo=int(Q*.70)
    def v(x,a,b,w=t): d.rectangle([x-w//2,a,x+w//2,b],fill=255)
    def h(y,a,b,w=t): d.rectangle([a,y-w//2,b,y+w//2],fill=255)
    if kind==0:
        for x in np.linspace(fr,Q-fr,10)[1:-1]: v(int(x),0,lo)
        for g in(.10,.36,.62):
            for k in range(-1,2): h(int(Q*g)+k*38,0,Q)
    elif kind==1:
        for x in np.linspace(fr,Q-fr,7): v(int(x),0,lo)
        for y in np.linspace(fr,lo,9): h(int(y),0,Q)
        for a in range(3):
            for b in range(3): x=int(fr+(Q-2*fr)*(a*2+1)/6);y=int(fr+(lo-fr)*(b*2+1)/6);d.rectangle([x-40,y-40,x+40,y+40],fill=0);d.rectangle([x-24,y-24,x+24,y+24],outline=255,width=t)
    else:
        for k in range(-14,15): d.line([(k*104,0),(k*104+lo,lo)],fill=255,width=t);d.line([(k*104+lo,0),(k*104,lo)],fill=255,width=t)
        for a in range(0,11):
            for b in range(0,8):
                x,y=a*104+(b%2)*52,b*104
                if y<lo: d.ellipse([x-30,y-30,x+30,y+30],fill=200);d.ellipse([x-10,y-10,x+10,y+10],fill=255)
    d.rectangle([0,lo,Q,Q],fill=0)
    m=np.asarray(im.resize((S,S),Image.LANCZOS),'f4')/255
    F=np.zeros((S,S));f=fr/Q;F[(X<f)|(X>1-f)|(Y<f)|(Y>1-f*.9)]=1;l=lo/Q;F[(Y>l)&(Y<l+f)]=1;pan=(Y>l+f)&(F==0)
    W=woodg(70,(196,190,182),(236,230,222))[0];pap=col((226,216,190),(246,240,222),.5+.18*fn(71,1.6)+.1*fn(72,.6,20));wood=(m>.5)|(F>0)|pan
    A=np.where((m[...,None]>.4)&(F[...,None]==0)&~pan[...,None],0,0)+0
    if kind==2:
        c=np.array([[.17,.42,.36],[.62,.17,.12],[.86,.62,.2]]);base=np.broadcast_to(c[0],(S,S,3));fl=m>.7;W2=mix(base,np.broadcast_to(c[1],(S,S,3)),(ndi.gaussian_filter((np.asarray(im.resize((S,S)))==200).astype('f4'),.6)>.3)[...,None]*1.);W2=np.where((np.asarray(im.resize((S,S),Image.NEAREST))==200)[...,None],c[1],W2);mm=m[...,None]
        a=pap*(1-mm)+W2*mm;fw=np.broadcast_to(c[0]*.95,(S,S,3));a=np.where(F[...,None]>0,fw*(.8+.2*W),a);a=np.where(pan[...,None],np.broadcast_to(np.array([.55,.2,.14]),(S,S,3))*(.75+.25*W),a)
    else:
        w0=W*rgb((104,74,48));mm=m[...,None];a=pap*(1-mm)+w0*mm;a=np.where(F[...,None]>0,w0*1.05,a);a=np.where(pan[...,None],w0*.92,a)
    h=ndi.gaussian_filter(m*7*(F==0)+F*12+pan*4,.8);return out(a,h,.7,aok=1.2)
def L19(): # dancheong beam: ends (meoricho) at u=0/1, plain green belly
    Q=1024;im=Image.new('RGB',(Q,Q),(58,112,98));d=ImageDraw.Draw(im);R=(168,52,38);G=(46,122,92);B=(40,72,140);Wt=(236,228,208);Yl=(214,160,58);K=(30,30,34)
    for m in(0,1):
        fx=lambda x:Q-x if m else x
        def bar(a,b,c): d.rectangle([min(fx(a),fx(b)),0,max(fx(a),fx(b)),Q],fill=c)
        bar(0,18,K);bar(18,34,Wt);bar(34,64,R);bar(64,76,Wt);bar(76,110,B)
        cx=fx(230)
        for r,c in((150,Wt),(142,G),(118,(120,180,140)),(100,Wt),(92,R),(66,(214,120,90)),(48,Yl),(22,R)):
            for k in range(8):
                a=k*np.pi/4;px,py=cx+np.cos(a)*r*.62,Q/2+np.sin(a)*r*1.55;q=r*.5;d.ellipse([px-q,py-q*2,px+q,py+q*2],fill=c)
        for r,c in((60,Wt),(52,Yl),(30,R)): d.ellipse([cx-r,Q/2-r*2,cx+r,Q/2+r*2],fill=c)
        for k,c in enumerate((Wt,B,(110,150,210),Wt,R,(220,120,90),Wt,G)): 
            x0=390+k*16;d.polygon([(fx(x0),0),(fx(x0+16),0),(fx(x0+66),Q/2),(fx(x0+16),Q),(fx(x0),Q),(fx(x0+50),Q/2)],fill=c)
    d.rectangle([0,0,Q,26],fill=K);d.rectangle([0,26,Q,40],fill=Wt);d.rectangle([0,Q-40,Q,Q-26],fill=Wt);d.rectangle([0,Q-26,Q,Q],fill=K)
    a=np.asarray(im.resize((S,S),Image.LANCZOS),'f4')/255;w=.9+.05*fn(80,1.,2,256,.06,1)+.05*fn(81,1.7);a=a*w[...,None];a=mix(a,rgb((120,100,80)),(st(1.4,2.6,fn(82,1.2))*.5)[...,None]);return out(a,fn(80,1.,2,256,.06,1),.3)
def L20(): # painted bracket/rafter band : flowers+stripes repeating
    Q=1024;im=Image.new('RGB',(Q,Q),(44,104,88));d=ImageDraw.Draw(im)
    for k in range(4):
        x=k*256;d.rectangle([x,0,x+18,Q],fill=(232,224,204));d.rectangle([x+18,0,x+60,Q],fill=(166,50,38))
        for j in range(4):
            cy=j*256+128;cx=x+158
            for r,c in((86,(236,228,208)),(78,(40,76,146)),(56,(120,160,214)),(40,(236,228,208)),(32,(176,54,40)),(14,(222,170,64))): d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c)
    a=np.asarray(im.resize((S,S),Image.LANCZOS),'f4')/255*(.92+.06*fn(83,1.4))[...,None];return out(a,fn(84,1.4),.25)
def L21():
    D,I=blocks(2,85,.4,.6);n=fn(86,2.0);a=col((196,148,72),(226,184,108),.5+.2*n+(ivar(I,2)-.5)*.3);a*=(.86+.14*st(0,.006,D))[...,None];return out(a,n+st(0,.006,D)*1.4,.3)
def L22():
    n=fn(87,1.8);f=fn(88,.7,10,256,.3,1);D,I=blocks(3,89,.4,.6);a=col((226,218,196),(242,236,220),.5+.16*n+.12*f);a*=(.95+.05*st(0,.004,D))[...,None];return out(a,f*.5,.25)
def L23(): D,I=blocks(8,90,.124,.126);return stone(D,I,91,(108,108,104),(146,146,140),.005,.012,(80,78,72),.6,4)
def L24(): # flower wall
    a,b=stone(*blocks(16,92,.12,.13),93,(150,84,58),(186,116,84),.004,.01,(222,214,198),.4,3);return a,b
def L25():
    w=np.sin(X*2*np.pi*128)*np.sin(Y*2*np.pi*128);f=fn(95,1.2,3,120,.3,1)+fn(96,1.2,3,120,1,.3);n=fn(97,2.2);a=.86+.035*w+.02*f+.03*n;return out(np.dstack([a,a,a*.985]),w*.6+f*.8+n*3,.35)
def L26():
    v=np.sin(Y*2*np.pi*64);f=fn(98,.8,4,256,.05,1);c=st(-.6,.2,np.abs(np.sin(X*np.pi*8))*2-1);a=col((168,140,84),(214,190,130),.5+.16*v+.15*f);a*=(.88+.12*c)[...,None];return out(a,v*1.6+f*.8+c*1.5,.4)
def L27():
    n=fn(99,1.7);r=fn(100,1.,6,120,.02,1);a=.86+.05*n+.05*r;return out(np.dstack([a]*3),r*.8+n,.3)
def L28():
    d0,d1,i=voro(7,101,.8,1.0,3);D=(d1-d0);f=fn(102,.9,6,256,1,.2);a=col((92,66,48),(158,108,76),.3+ivar(i,1)*.5+.18*f);a*=(.4+.6*st(.01,.05,D))[...,None];return out(a,st(.01,.08,D)*10+f*2.4,.7)
def foliage(kind):
    Q=1024;im=Image.new('L',(Q,Q),0);co=Image.new('RGB',(Q,Q),(46,62,30) if kind==0 else (62,84,34));d=ImageDraw.Draw(im);e=ImageDraw.Draw(co);r=np.random.default_rng(7+kind)
    if kind==0:
        for _ in range(420):
            a=r.random()*6.283;q=430*np.sqrt(r.random());cx,cy=512+np.cos(a)*q,512+np.sin(a)*q*.86;g=r.uniform(.55,1.25);c=(int(56*g),int(78*g),int(38*g))
            for k in range(26):
                t=r.random()*6.283;l=r.uniform(26,58);p=[(cx,cy),(cx+np.cos(t)*l,cy+np.sin(t)*l*.8)];d.line(p,fill=255,width=4);e.line(p,fill=c,width=5)
    else:
        for _ in range(1500):
            a=r.random()*6.283;q=460*np.sqrt(r.random());cx,cy=512+np.cos(a)*q,512+np.sin(a)*q;g=r.uniform(.55,1.3);t=r.random()*3.14;l=r.uniform(14,26);w=l*.45;c=(int(82*g),int(110*g),int(46*g))
            p=[(cx+np.cos(t)*l,cy+np.sin(t)*l),(cx-np.sin(t)*w,cy+np.cos(t)*w),(cx-np.cos(t)*l,cy-np.sin(t)*l),(cx+np.sin(t)*w,cy-np.cos(t)*w)];d.polygon(p,fill=255);e.polygon(p,fill=c)
    al=np.asarray(im.resize((S,S),Image.LANCZOS),'f4')/255;a=np.asarray(co.resize((S,S),Image.LANCZOS),'f4')/255;h=ndi.gaussian_filter(a.mean(2)*40,1.);return out(a,h,.4,b=al)
F=[L0,L1,L2,L3,L4,L5,giwa,L7,lambda:woodg(30,(70,50,34),(128,94,62)),lambda:woodg(34,(128,94,58),(178,138,90),1,8),L10,L11,L12,L13,L14,L15,lambda:lattice(0),lambda:lattice(1),lambda:lattice(2),L19,L20,L21,L22,L23,L24,L25,L26,L27,L28,lambda:foliage(0),lambda:foliage(1),lambda:woodg(75,(212,208,204),(244,242,238),.7)]
def run(i): return F[i]()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,range(32)))
    A=np.zeros((S*4,S*8,3));B=np.zeros_like(A)
    for i,(a,b) in enumerate(R): y,x=divmod(i,8);A[y*S:(y+1)*S,x*S:(x+1)*S]=a;B[y*S:(y+1)*S,x*S:(x+1)*S]=b
    u=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
    u(A).save('jongno/tex/albedo.jpg',quality=88,subsampling=0);u(B).save('jongno/tex/normal.jpg',quality=80,subsampling=0);u(A).resize((2048,1024),Image.LANCZOS).save(WORK+'/t.png')
    print([tuple((r[0].reshape(-1,3).mean(0)*255).astype(int).tolist()) for r in R][:16])
