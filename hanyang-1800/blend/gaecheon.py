# The dredged stream Gaecheon and its bridges, as in early summer 1800. build(kind, lod). Metres; y=0 is the top of the bank, the bed lies 3.1 m lower.
# Bridges: x runs along the stream, z across it. Bank walls: face toward +z. Shops: front toward +z.
from dongdae import *
import dongdae as Do
from PIL import Image,ImageDraw,ImageFilter
BED=-3.12;WET='#6f6a5c'
def gst(rg,lo=.80,hi=1.06,c=ST):return (GRAN,lin(c)*rg.uniform(lo,hi)*np.array([1,rg.uniform(.97,1.01),rg.uniform(.90,1.02)]))
def damp(m): # stone that stands in the stream: a dark tide mark, green just above the water, streaks below the joints of the deck
    from numpy import sin
    for i in range(len(m.c)):
        c=np.array(m.c[i],float);p=m.p[i];k=np.isin(np.floor(c[:,3]),[GRAN,STONE]);y=p[:,1]+.10*sin(p[:,0]*2.3+p[:,2]*1.7)+.05*sin(p[:,0]*7.1-p[:,2]*5.3)
        t=np.clip((-1.75-y)/.75,0,1)*k;g=np.clip(1-np.abs(y+2.45)/.42,0,1)*k;c[:,:3]*=(1-t[:,None]*np.array([.50,.47,.52]));c[:,:3]*=(1-g[:,None]*np.array([.22,.06,.34]))
        s=np.clip(np.sin(p[:,0]*3.7+1.3*np.sin(p[:,2]*2.1))*.5+.5,0,1)**6*np.clip((y+2.2)/1.2,0,1)*np.clip((-.1-y)/.3,0,1)*k;c[:,:3]*=1-.26*s[:,None];m.c[i]=c
def post(m,x,z,s,y0,y1,rg,a=0.,tap=.03,c=ST): # square pillar, a little narrower at the top
    m.push(x,0,z,a+rg.normal(0,.008));g=gst(rg,c=c);h=y1-y0;n=1 if m.lod else max(2,int(h/.42));Y=np.linspace(y0,y1,n+1);e=.0 if m.lod else .035
    q=[(-1,1),(1,1),(1,-1),(-1,-1)]
    for k in range(4):
        (xa,za),(xb,zb)=q[k],q[(k+1)%4];U=np.array([0,.5,1.]) if m.lod else np.array([0,.09,.5,.91,1.]);d=np.array([(xb-xa)/2,(zb-za)/2]);nn=np.array([d[1]*-1,d[0]]);nn=np.array([(xa+xb)/2,(za+zb)/2])
        G=[];N=[]
        for u in U:
            for y in Y:
                w=s/2*(1-tap*(y-y0)/h)+(0 if m.lod else .010*math.sin(y*5.1+x*3));p=np.array([xa+(xb-xa)*u,za+(zb-za)*u])*w;t=nn.copy()
                if u in(0,1) and not m.lod:o=np.array([xa,za]) if u==0 else np.array([xb,zb]);p=p-o*e*.45;t=nn+(o-nn)*.8;t=t/np.linalg.norm(t)
                G.append([p[0],y,p[1]]);N.append([t[0],0,t[1]])
        G=np.array(G).reshape(len(U),len(Y),3);N=np.array(N).reshape(G.shape);UV=np.stack([np.tile(U[:,None]*s,(1,len(Y))),np.tile(Y,(len(U),1))],-1)/1.5+rg.random(2);m.grid(G,UV,g,N=N) if np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])@np.r_[nn[0],0,nn[1]]>0 else m._gridf(G,UV,g,N)
    w=s/2*(1-tap);m.box(-w,y1-.02,-w,w,y1,w,g,0,2,skip='y-') if not m.lod else None;m.solid(-s*.5,-s*.5,s*.5,s*.5,y0,y1);m.pop()
def cross(m,z,X,y0,y1,w,out,rg): # beam stones over one row of pillars, joints above the pillars, the outer ends rounded and standing out
    x0,x1=X[0]-out,X[-1]+out;J=[x0]+[x for x in X[1:-1]][::2]+[x1];h=y1-y0
    if J[-1]-J[-2]<1.4:J.pop(-2)
    for a,b in zip(J[:-1],J[1:]):
        g=gst(rg);m.box(a+.006,y0,z-w/2,b-.006,y1,z+w/2,g,.03,.6,ax=0)
    if not m.lod:
        for x,s in((x0,-1),(x1,1)):t=np.linspace(-PI/2,PI/2,9);m.push(x,0,z,s*PI/2);[m.grid(np.stack([np.stack([np.full(9,u),(y0+y1)/2+np.sin(t)*h/2*.99,np.cos(t)*h*.30],-1) for u in(-w/2+.01,w/2-.01)]),np.stack([np.stack([np.full(9,u),t*.3],-1) for u in(0,w)]),g)];[m.add(np.c_[np.full(9,u),(y0+y1)/2+np.sin(t)*h/2*.99,np.cos(t)*h*.30],np.tile([np.sign(u),0,0],(9,1)),np.c_[t,t],[[0,i,i+1] for i in range(1,8)],g) for u in(-w/2+.01,w/2-.01)];m.pop()
def deck(m,X,Z,y,rg,wl=.50,h=.46,t=.26,edge=None): # long stones on the lines X from row to row (Z), floor slabs across between them. y(z) = height of the top
    for i,x in enumerate(X):
        for a,b in zip(Z[:-1],Z[1:]):
            ya,yb=y(a),y(b);g=gst(rg,.86,1.08);w=wl*rg.uniform(.92,1.08) if not m.lod else wl;m.beam([x,(ya+yb)/2-h/2+0*a,a+.006],[x,(ya+yb)/2-h/2+1e-6,b-.006],w,h,g,bv=.03,seg=.6) if abs(ya-yb)<1e-6 else m.beam([x,ya-h/2,a+.006],[x,yb-h/2,b-.006],w,h,g,bv=.03,seg=.6)
    for xa,xb in zip(X[:-1],X[1:]):
        for a,b in zip(Z[:-1],Z[1:]):
            n=1 if m.lod else max(1,int(round((b-a)/.78)));c=np.cumsum(np.r_[0,rg.uniform(.8,1.2,n)]);c=a+c/c[-1]*(b-a)
            for p,q in zip(c[:-1],c[1:]):yp,yq=y(p),y(q);m.push((xa+xb)/2,(yp+yq)/2-.018+(rg.normal(0,.006) if not m.lod else 0),(p+q)/2,0,-math.atan2(yq-yp,q-p) if yp!=yq else 0);w=(xb-xa)-wl;m.box(-w/2-.03,-t,-(q-p)/2+.006,w/2+.03,0,(q-p)/2-.006,gst(rg,.84,1.10),.022,.5,ax=0);m.pop()
def floors(m,x0,x1,z0,z1,y,st=.6):
    n=max(1,int(round((z1-z0)/st)));Z=np.linspace(z0,z1,n+1);last=None
    for a,b in zip(Z[:-1],Z[1:]):
        v=round(y((a+b)/2),3)
        if last and abs(last[2]-v)<1e-3:last[1]=b
        else:
            if last:m.floor(x0,last[0],x1,last[1],last[2])
            last=[a,b,v]
    m.floor(x0,last[0],x1,last[1],last[2])
# ---- stones of the royal tomb: raised pictures cut from a drawing
def hmap(w,h,draw,px=110,bl=1.25): # drawing in metres (0..w right, 0..h down) -> smooth heights
    s=px*4;im=Image.new('L',(int(w*s),int(h*s)),0);d=ImageDraw.Draw(im);draw(d,s);im=im.resize((int(w*px),int(h*px)),Image.BOX);k=np.asarray(im,'f4')/255;import cv2;return cv2.GaussianBlur(k,(0,0),bl)*.7+cv2.GaussianBlur(k,(0,0),bl*2.6)*.3
def relief(m,x,y,z,w,h,H,g,dep=.055,flip=False,step=.020): # front faces +z, x,y = lower left corner
    if m.lod:m.box(x+.006,y,z-.2,x+w-.006,y+h,z,g,0,3);return
    nx,ny=int(w/step),int(h/step);U,V=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1),indexing='ij');import cv2;f=lambda u,v:cv2.remap(H,(u*(H.shape[1]-1)).astype('f4'),((1-v)*(H.shape[0]-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    q=(1-U,1-V) if flip else (U,V);e=.006;h0=f(*q);du=(f(q[0]+e/w,q[1])-f(q[0]-e/w,q[1]))*dep/(2*e);dv=(f(q[0],q[1]+e/h)-f(q[0],q[1]-e/h))*dep/(2*e);du,dv=(-du,-dv) if flip else (du,dv);N=np.stack([-du*1.25,-dv*1.25,np.ones_like(du)],-1);N/=np.linalg.norm(N,axis=2,keepdims=True)
    P=np.stack([x+.004+U*(w-.008),y+V*h,z+h0*dep],-1);b0=len(m.c);m.grid(P,np.stack([U*w,V*h],-1)/1.5+m.rg.random(2),g,N=N);c=m.c[-1];k=h0.reshape(-1);c[:,:3]*=(.42+.64*np.clip(k*1.5,0,1))[:,None] # dust and soot settle in the ground of the relief
def pl(d,s,P,v):d.polygon([(x*s,y*s) for x,y in P],fill=int(v*255))
def el(d,s,x,y,rx,ry,v):d.ellipse([(x-rx)*s,(y-ry)*s,(x+rx)*s,(y+ry)*s],fill=int(v*255))
def ln(d,s,P,w,v): # brush line with round ends
    q=np.array(P,float);r=[]
    for a,b in zip(q[:-1],q[1:]):r+=list(a+(b-a)*t for t in np.linspace(0,1,max(2,int(np.linalg.norm(b-a)*s/3)),endpoint=False))
    r.append(q[-1]);n=len(r)
    for i,(x,y) in enumerate(r):e=(w if np.isscalar(w) else np.interp(i/n,np.linspace(0,1,len(w)),w))/2;d.ellipse([(x-e)*s,(y-e)*s,(x+e)*s,(y+e)*s],fill=int(v*255))
def crv(P,n=12):
    p=np.array(P,float);p=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]];o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):a,b,c,d=p[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-2]])
def cld(d,s,x,y,r,f,v=.5): # cloud head: two curls and a tail
    for ox,oy,q in((-.55,.12,.42),(0,-.14,.55),(.55,.14,.40)):el(d,s,x+f*ox*r,y+oy*r,q*r,q*r*.9,v)
    for ox,oy,q in((-.55,.12,.42),(0,-.14,.55),(.55,.14,.40)):t=np.linspace(.4,5.6,20);ln(d,s,np.c_[x+f*(ox*r+np.cos(t)*q*r*.62*(1-t/9)),y+oy*r+np.sin(t)*q*r*.58*(1-t/9)],.012,v-.24)
    ln(d,s,crv([(x+f*.7*r,y+.3*r),(x+f*1.4*r,y+.36*r),(x+f*2.1*r,y+.05*r)]),[.10*r*2,.12*r,.02],v)
def guard(k): # one of the guardian figures: robed, crowned, a halo behind the head, clouds underfoot
    w,h=1.02,1.62
    def f(d,s):
        X=lambda x:.51+(x if k%2 else -x);R=np.random.default_rng(50+k);pl(d,s,[(0,0),(w,0),(w,h),(0,h)],.62);pl(d,s,[(.055,.055),(w-.055,.055),(w-.055,h-.055),(.055,h-.055)],.05)
        for y in(.30,.74,1.18):cld(d,s,X(-.36),y,.075,1 if k%2 else -1,.30);cld(d,s,X(.37),y+.16,.065,-1 if k%2 else 1,.28)
        el(d,s,.51,.40,.215,.215,.34);el(d,s,.51,.40,.180,.180,.16)
        ln(d,s,crv([(X(-.20),.58),(X(-.40),.78),(X(-.34),1.02),(X(-.44),1.26)]),[.03,.045,.04,.008],.42);ln(d,s,crv([(X(.20),.58),(X(.41),.74),(X(.36),1.00),(X(.45),1.22)]),[.03,.045,.04,.008],.42) # scarf blown out
        pl(d,s,[(.51-.155,.60),(.51+.155,.60),(.51+.20,.95),(.51+.27,1.40),(.51-.27,1.40),(.51-.20,.95)],.60);el(d,s,.51-.13,.64,.085,.10,.62);el(d,s,.51+.13,.64,.085,.10,.62)
        for i,x in enumerate(np.linspace(-.20,.20,7)):ln(d,s,crv([(.51+x*.55,.98),(.51+x*.95,1.18),(.51+x*1.25,1.39)]),.014,.34)
        pl(d,s,[(.51-.17,.90),(.51+.17,.90),(.51+.18,.955),(.51-.18,.955)],.74);ln(d,s,crv([(.51-.08,.95),(.51-.10,1.12),(.51-.06,1.34)]),.035,.70);ln(d,s,crv([(.51+.08,.95),(.51+.10,1.12),(.51+.06,1.34)]),.035,.70)
        for q in(-1,1):pl(d,s,[(.51+q*.18,.62),(.51+q*.25,.80),(.51+q*.27,1.10),(.51+q*.16,1.12),(.51+q*.08,.90),(.51+q*.05,.80)],.72);[ln(d,s,crv([(.51+q*.20,.70),(.51+q*(.23-.03*j),.86),(.51+q*(.24-.045*j),1.08)]),.012,.50) for j in range(3)]
        el(d,s,.51,.80,.075,.055,.92);[ln(d,s,[(.51-.05+.025*j,.775),(.51-.04+.02*j,.825)],.007,.70) for j in range(5)]
        t=k%4 # what the figure holds: sword, spear, mace, a flower
        if t==0:ln(d,s,[(X(.02),.98),(X(-.12),.30)],[.03,.045,.045,.01],.88)
        elif t==1:ln(d,s,[(X(.16),1.36),(X(.12),.22)],.022,.86);pl(d,s,[(X(.12)-.035,.28),(X(.12),.11),(X(.12)+.035,.28)],.9)
        elif t==2:ln(d,s,[(X(.0),.98),(X(-.02),.62)],.026,.9);el(d,s,X(-.02),.62,.045,.05,.95)
        else:ln(d,s,crv([(X(.0),.82),(X(.14),.66),(X(.15),.50)]),.018,.86);[el(d,s,X(.15)+.035*math.cos(a),.47+.03*math.sin(a),.026,.026,.92) for a in np.linspace(0,6.28,7)[:-1]]
        el(d,s,.51,.545,.065,.06,.62);el(d,s,.51,.42,.092,.118,.92);[ln(d,s,[(.51+q*.055,.40),(.51+q*.025,.405)],.010,.62) for q in(-1,1)];ln(d,s,[(.51,.40),(.51,.452)],.018,1.);ln(d,s,[(.51-.026,.485),(.51+.026,.485)],.009,.66);[el(d,s,.51+q*.095,.43,.018,.038,.84) for q in(-1,1)]
        pl(d,s,[(.51-.10,.345),(.51+.10,.345),(.51+.085,.26),(.51+.045,.29),(.51,.205),(.51-.045,.29),(.51-.085,.26)],.96);el(d,s,.51,.30,.020,.020,.70)
        for q in(-1,1):pl(d,s,[(.51+q*.05,1.385),(.51+q*.16,1.385),(.51+q*.19,1.45),(.51+q*.05,1.45)],.84)
        [cld(d,s,.51+x,1.50+.02*(i%2),.085,(-1)**i,.55) for i,x in enumerate((-.30,-.10,.11,.31))]
    return w,h,hmap(w,h,f)
def scrl(w,h,seed=1): # running vine with leaves between plain borders
    def f(d,s):
        pl(d,s,[(0,0),(w,0),(w,h),(0,h)],.60);pl(d,s,[(.04,.05),(w-.04,.05),(w-.04,h-.05),(.04,h-.05)],.05);n=max(1,round((w-.1)/(h*.95)));p=(w-.1)/n;X=np.linspace(.05,w-.05,80);ln(d,s,np.c_[X,h/2+h*.23*np.sin((X-.05)/p*2*PI+seed)],.034,.62)
        for i in range(n*2):
            x=.05+p*(i/2+.25)-(seed/(2*PI)*p)%(p/2);q=1 if i%2 else -1
            if not .16<x<w-.16:continue
            t=np.linspace(0,4.6,26);ln(d,s,np.c_[x+np.cos(t*q)*h*.19*(1-t/7),h/2+q*h*.05+np.sin(t*q)*h*.19*(1-t/7)],[.03,.028,.012],.68)
            for a in(.6,1.5,2.5,3.6):ln(d,s,[(x+h*.17*math.cos(a*q),h/2+q*h*.05+h*.17*math.sin(a*q)),(x+h*.31*math.cos(a*q+.35),h/2+q*h*.05+h*.31*math.sin(a*q+.35))],[.02,.052,.008],.74)
    return w,h,hmap(w,h,f)
def vajra(bell=False): # the thunderbolt and the hand bell of esoteric ritual
    w,h=.74,1.62
    def f(d,s):
        pl(d,s,[(0,0),(w,0),(w,h),(0,h)],.60);pl(d,s,[(.05,.05),(w-.05,.05),(w-.05,h-.05),(.05,h-.05)],.05);c=w/2
        for y,a in((.24,1),(1.40,-1)):cld(d,s,c-.18,y,.07,a,.36);cld(d,s,c+.18,y+.05,.06,-a,.34)
        ln(d,s,[(c,.56),(c,1.08)],.055,.72);el(d,s,c,.82,.062,.075,.88);[el(d,s,c,y,.058,.022,.80) for y in(.70,.94)]
        for q in((-1,1) if not bell else(-1,)):
            y=.82+q*.24
            for x in(-.10,0,.10):ln(d,s,crv([(c,y),(c+x*1.5,y+q*.10),(c+x*1.15,y+q*.22),(c+x*.1,y+q*.31)]),[.03,.05,.035,.012],.84)
        if bell:pl(d,s,[(c-.07,1.02),(c+.07,1.02),(c+.12,1.10),(c+.14,1.24),(c+.19,1.34),(c-.19,1.34),(c-.14,1.24),(c-.12,1.10)],.84);ln(d,s,[(c-.135,1.24),(c+.135,1.24)],.014,.55);el(d,s,c,1.375,.03,.03,.8)
        else:0
    return w,h,hmap(w,h,f)
# ---- Gwangtonggyo, 1410: about 12 m long and 15 m wide
def gwt(lod):
    m=Mesh(1301,lod);rg=m.rg;X=np.linspace(-6.95,6.95,8);yt=.30;zf=6.12;F=lambda z:yt-.05*max(0,abs(z)-6.2)**1.2
    m.quad([-7.2,-3.0,-zf],[-7.2,-3.0,zf],[7.2,-3.0,zf],[7.2,-3.0,-zf],(EARTH2,'#6a6152'),seg=1.2) if 0 else None
    for z in(-2.06,2.06):
        for i,x in enumerate(X):m.push(x,0,z,rg.normal(0,.05));m.box(-.56,-3.5,-.56,.56,-2.86+rg.normal(0,.03),.56,gst(rg,.7,.95),.05,.6);m.pop();post(m,x,z,.60,-2.92,-.60,rg,0,.05,ST if (i+int(z>0))%3 else OLD)
        cross(m,z,X,-.62,-.16,.66,.62,rg)
    # carved characters on the pillars: 1760 on one, 1773 on another
    for (i,z,t) in((3,2.06,'庚辰地平'),(4,-2.06,'癸巳更濬')):s=1 if z>0 else -1;m.push(X[i],-1.72,z,0 if s>0 else PI);runs(m,t,0,0,.31,.299,(GRAN,'#4c463c'),1.06,True);m.pop()
    deck(m,X,[-7.05,-6.35,-2.06,2.06,6.35,7.05],F,rg,.56,.46,.27);floors(m,-7.35,7.35,-7.05,7.05,F)
    # abutments: big stones below, the panels of the old tomb above, vine bands on top
    G=[guard(k) for k in range(6)] if not lod else None;V=[scrl(1.9,.40,1+k) for k in range(3)] if not lod else None;D=[vajra(),vajra(True)] if not lod else None
    for s in(1,-1):
        m.push(0,0,0,PI if s>0 else 0);z=-zf;B=lambda **k:None
        if lod:m.box(-7.25,-3.5,z-.55,7.25,.03,z,(GRAN,ST),0,2)
        else:
            m.box(-7.25,-3.5,z-.6,7.25,.03,z-.07,(EARTHW,'#4c463c'),0,2);crs(m,-7.25,7.25,-3.5,-2.98,z+.05,rg,None,1.2,2.2,.5,OLD,.02);crs(m,-7.25,7.25,-2.98,-2.56,z+.01,rg,None,1.1,2.0,.5,OLD,.015)
            y=-2.55;x=-7.25;seq=[('p',.62),('G',0),('p',.40),('D',0),('p',.40),('G',1),('p',1.0),('G',2),('p',.40),('D',1),('p',.40),('G',3),('p',1.0),('G',4),('p',.40),('D',0),('p',.40),('G',5),('p',.0)] if s>0 else [('p',1.3),('D',1),('p',.40),('G',4),('p',.40),('G',2),('p',1.4),('D',0),('p',.40),('G',1),('p',.40),('G',5),('p',1.4),('D',1),('p',.40),('G',3),('p',.0)]
            for t,v in seq:
                if t=='p':w=v if v else 7.25-x;x_=x;x+=w;[m.box(x_+.006+j*w/max(1,round(w/1.2)),y+.004,z-.3,x_+(j+1)*w/max(1,round(w/1.2))-.006,y+1.62,z+rg.normal(.0,.012),gst(rg,.76,1.0),.025,.6) for j in range(max(1,round(w/1.2)))]
                else:
                    w,h,H=(G if t=='G' else D)[v];up=s<0 and (t,v) in(('G',2),('G',5),('D',0)) # stones of the south side that were set upside down
                    relief(m,x,y,z,w,h,H,gst(rg,1.0,1.12,'#cfc8ba'),.085,up);x+=w
            x=-7.25;k=0
            while x<7.2:
                w,h,H=V[k%3];w_=min(w,7.25-x)
                if w_>1.8:relief(m,x,-.92,z+.02,w,h,H,gst(rg,.90,1.05,'#c6beae'),.055,s<0 and k%4==1)
                else:crs(m,x,7.25,-.92,-.52,z+.02,rg)
                x+=w_;k+=1
            crs(m,-7.25,7.25,-.51,.03,z+.05,rg,None,1.5,2.4,.6,ST)
        m.solid(-7.3,z-.6,7.3,z+.05,-4,-.1);m.pop()
    # stone rails
    for x in(-7.12,7.12):rail(m,x,-6.75,6.75,yt,rg)
    if not lod:m.push(0,0,0);rowof(m,PEBB(),[(rg.uniform(-7,7),-3.02,rg.uniform(-5.6,5.6)) for _ in range(120)],(.6,2.2),.25);m.pop()
    damp(m);return m
def pebb(q):q.lathe([(0,-.04),(.06,-.03),(.085,.0),(.06,.035),(0,.045)],(GRAN,'#b5aa96'),8)
PEBB=lambda:proto(pebb,'pebb')
def rail(m,x,z0,z1,y,rg,n=7,h=1.14): # posts with lotus-bud heads, a round-edged hand rail on short cloud-cut stones between them
    Z=np.linspace(z0,z1,n+1)
    for z in Z:
        g=gst(rg,.88,1.05);m.box(x-.15,y-.25,z-.15,x+.15,y+h,z+.15,g,.022,.5);m.lathe([(.12,0),(.10,.035),(.135,.06),(.165,.10),(.15,.17),(.085,.24),(.035,.30),(0,.32)][::-1] if 0 else [(0,.33),(.035,.30),(.095,.23),(.155,.15),(.165,.10),(.135,.06),(.10,.035),(.125,0)],g,14 if not m.lod else 5,x,y+h,z);m.solid(x-.16,z-.16,x+.16,z+.16,y-1,y+h+.3)
    for a,b in zip(Z[:-1],Z[1:]):
        g=gst(rg,.88,1.05);k=6 if m.lod else 8;m.tube([[x,y+.86,a+.12],[x,y+.86,(a+b)/2],[x,y+.86,b-.12]],.095,g,k,cap=False,seg=.6);m.box(x-.12,y-.06,a+.15,x+.12,y+.16,b-.15,g,.02,.6)
        for t in((.5,) if m.lod else (.28,.72)):zz=a+(b-a)*t;m.push(x,y+.14,zz,PI/2);m.poly([(-.12,0),(.12,0),(.085,.12),(.10,.24),(.19,.36),(.165,.47),(.10,.44),(.09,.66),(-.09,.66),(-.10,.44),(-.165,.47),(-.19,.36),(-.10,.24),(-.085,.12)],.15,g,.014);m.pop()
        m.solid(x-.12,a,x+.12,b,y-1,y+.98)
# ---- Supyogyo, 1420: about 27 m long, forty-five pillars in nine rows, no rail before the 1890s
def sbr(seed,W,C,rows,np_,s=.52,rise=.0,two=False,out=.42,ins=None,app=1.15,wl=.46):
    def g(lod):
        m=Mesh(seed,lod);rg=m.rg;X=np.linspace(-W/2+.34,W/2-.34,np_);c=C/2;Z=np.linspace(-c,c,rows+2);e=c+app;F=lambda z:.16+rise*(1-min(1,abs(z)/e)**2)
        for j,z in enumerate(Z[1:-1]):
            yt=F(z)-.44;yb=yt-.46
            for i,x in enumerate(X):
                m.push(x,0,z,rg.normal(0,.06));m.box(-s*.92,-3.6,-s*.92,s*.92,-2.92+rg.normal(0,.04),s*.92,gst(rg,.68,.92),.05,.6);m.pop();cc=ST if rg.random()<.7 else OLD
                if two:ym=-1.62+rg.normal(0,.05);post(m,x,z,s*1.04,-2.97,ym,rg,0,.0,cc);post(m,x,z,s*.96,ym+.004,yb,rg,PI/4,.03,cc) # the upper stone stands with a corner to the current
                else:post(m,x,z,s*rg.uniform(.92,1.06),-2.97,yb,rg,rg.normal(0,.05),.03,cc)
            cross(m,z,X,yb,yt,.60,out,rg)
        deck(m,X,[-e,*Z,e],F,rg,wl,.44,.25);floors(m,-W/2,W/2,-e,e,F)
        for q in(1,-1):
            m.push(0,0,0,PI if q>0 else 0);z=-c+.02
            if lod:m.box(-W/2-.1,-3.5,z-.55,W/2+.1,-.08,z,(GRAN,ST),0,2)
            else:m.box(-W/2-.05,-3.5,z-.6,W/2+.05,-.08,z-.08,(EARTHW,'#4c463c'),0,2);y=-3.5;H=[.55,.52,.50,.49,.47,.45,.44];[crs(m,-W/2-.1,W/2+.1,sum(H[:k])+y,sum(H[:k+1])+y,z+.05-.012*k,rg,None,.8,1.7,.5,[OLD,ST][k%2],.015) for k in range(len(H))]
            m.solid(-W/2-.1,z-.6,W/2+.1,z+.05,-4,-.1);m.pop()
        if ins and not lod:
            for (i,j,t) in ins:x,z=X[i],Z[1:-1][j];m.push(x,-2.16 if two else -1.9,z,PI/2);runs(m,t,0,0,.23,s*(1.04 if two else 1)/2+.002,(GRAN,'#4c463c'),1.02,True);m.pop()
        damp(m);return m
    return g
sup=sbr(1302,7.5,23.4,9,5,.54,.30,True,.50,((4,4,'庚辰地平'),(4,3,'丁亥改造')))
bra=sbr(1303,8.,10.9,2,4,.56,.06);brb=sbr(1304,7.,16.4,4,4,.54,.10);brc=sbr(1305,7.,24.6,8,4,.52,.16)
# ---- the water gauge beside Supyogyo
def gau(lod):
    m=Mesh(1306,lod);rg=m.rg;y0=BED;g=gst(rg,.98,1.,'#c8c0b0');m.box(-.62,y0-.5,-.55,.62,y0+.42,.55,gst(rg,.8,.9),.05,.4);m.box(-.40,y0+.42,-.34,.40,y0+.62,.34,gst(rg,.85,.95),.05,.4)
    y=y0+.60;H=2.85;w=.125;m.box(-w,y,-w*.8,w,y+H,w*.8,g,.012,.12 if not lod else 3);k=.215
    if not lod:
        N='一二三四五六七八九十'
        for i in range(10):
            yy=y+.32+i*k;m.box(-w+.012,yy-.006,w*.8,w-.012,yy+.006,w*.8+.0025,(GRAN,'#3a352d'),0,1);runs(m,N[i],.012,yy+k*.52,.125,w*.8+.0025,(GRAN,'#3a352d'))
        for i,(n,c) in enumerate(((3,'渴水'),(6,'平水'),(9,'大水'))): # the back: a mark at three, six and nine feet
            m.push(0,y+.32+(n-1)*k,-w*.8-.002,PI);t=np.linspace(0,2*PI,17);[m.box(-.055,j-.005,0,.055,j+.005,.002,(GRAN,'#3a352d'),0,1) for j in(0,)];[m.beam([.045*math.cos(a),.045*math.sin(a),.001],[.045*math.cos(b),.045*math.sin(b),.001],.012,.003,(GRAN,'#3a352d'),bv=0) for a,b in zip(t[:-1],t[1:])];m.pop()
    m.lathe([(0,.34),(.05,.33),(.09,.28),(.20,.17),(.30,.10),(.33,.05),(.30,.0),(.10,-.01)],g,8 if lod else 18,0,y+H,0) # head stone
    m.solid(-.55,-.5,.55,.5,y0-1,y0+.62);m.solid(-.13,-.11,.13,.11,y0,y+H);damp(m);return m
# ---- the banks: field granite of 1773 in level courses, leaning back a little, a coping of long stones
FZ=lambda y:.07+.082*max(0,-y)
def ban(seed,L=6.1,drain=False,gap=False):
    def g(lod):
        m=Mesh(seed,lod);rg=m.rg;hs=[.40,.44,.50,.50,.56,.60,.64]
        if lod:m.quad([-L/2,-3.5,FZ(-3.5)-.04],[L/2,-3.5,FZ(-3.5)-.04],[L/2,.0,FZ(0)-.04],[-L/2,.0,FZ(0)-.04],(GRAN,'#5c564a'),seg=2)
        else:m.quad([-L/2,-3.6,FZ(-3.6)-.10],[L/2,-3.6,FZ(-3.6)-.10],[L/2,.0,FZ(0)-.10],[-L/2,.0,FZ(0)-.10],(EARTHW,'#4e473b'),seg=1.)
        y=-.22;hole=(-.42,.42,-2.0,-1.35) if drain else None
        for k,h in enumerate(hs):
            segs=[(-L/2,L/2)]
            if hole and y-h<hole[3]-.05 and y>hole[2]+.05:segs=[(-L/2,hole[0]),(hole[1],L/2)]
            for a,b in segs:
                x=a
                while x<b-.02:
                    e=x+rg.uniform(.55+.05*k,1.05+.08*k);e=b if b-e<.42 else e;c=gst(rg,.72,1.08,rg.choice([ST,OLD,'#b8ad98','#a69c88']));z=FZ(y-h/2)+(rg.normal(0,.022) if not lod else 0)
                    if lod:m.quad([x+.012,y-h+.012,FZ(y-h)],[e-.012,y-h+.012,FZ(y-h)],[e-.012,y-.012,FZ(y)],[x+.012,y-.012,FZ(y)],c,seg=4)
                    else:m.push(0,0,z,0,-.080);m.box(x+.006,y-h+.005,-.34,e-.006,y-.005+rg.normal(0,.006),0,c,.035,.55,ax=0,skip='z-') if 0 else None;m.pop();m.box(x+.006,y-h+.005,z-.34,e-.006,y-.005+rg.normal(0,.006),z,c,.035,.55,ax=0,skip='z-')
                    x=e
            y-=h
        x=-L/2 # coping
        while x<L/2-.02:e=x+rg.uniform(1.2,2.0);e=L/2 if L/2-e<.8 else e;m.box(x+.006,-.23,-.46,e-.006,.035+(rg.normal(0,.008) if not lod else 0),FZ(0)+.075,gst(rg,.84,1.08),.03,.7,ax=0);x=e
        if drain:
            z=FZ(-1.7);m.box(-.62,-1.36,z-.6,.62,-1.10,z+.10,gst(rg),.03,.6);m.box(-.55,-2.22,z-.7,.55,-2.0,z+.26,gst(rg),.03,.6);m.box(-.42,-2.0,z-.75,.42,-1.36,z-.70,(EARTHW,'#14110d'),0,2);[m.box(s*.42-.02,-2.0,z-.7,s*.42+.02,-1.36,z-.02,(GRAN,'#5a5448'),0,2) for s in(1,-1)]
            if not lod:m.grid(np.array([[[a,-2.0+.012,z-.6],[a,-2.0+.012,z+.24],[a*.9,-2.9,z+.36]] for a in(-.13,-.04,.05,.12)]),np.array([[[a,0],[a,.8],[a,1.7]] for a in(0,.1,.2,.3)]),(GRAN,'#2f2c22'))
        if not lod: # weeds in the joints and at the foot
            P=[];M_=[]
            for _ in range(26):yy=-rg.uniform(.25,1.9);P.append((rg.uniform(-L/2,L/2),yy,FZ(yy)-.02));M_.append(rotm(rg.uniform(-.8,.8),rg.uniform(.5,1.1))*rg.uniform(.22,.5))
            for _ in range(24):P.append((rg.uniform(-L/2,L/2),-2.95,FZ(-2.9)+rg.uniform(.02,.35)));M_.append(rotm(rg.uniform(0,6.28),rg.normal(0,.15))*rg.uniform(.4,.95))
            for _ in range(20):P.append((rg.uniform(-L/2,L/2),.0,-rg.uniform(.45,.75)));M_.append(rotm(rg.uniform(0,6.28),rg.normal(0,.15))*rg.uniform(.35,.8))
            rows_(m,proto(Gb.wgr,'wgrass'),P,M_,[lin(rg.choice(['#ffffff','#dfe6c8','#e8dca8']))*rg.uniform(.7,1.05) for _ in P])
        m.solid(-L/2,-.4,L/2,FZ(0)+.05,-4,.0);damp(m);return m
    return g
def ems(lod): # steps down to the water beside the wall; they begin at x=-1.9 and go down toward +x
    m=Mesh(1314,lod);rg=m.rg;n=10;H=2.86
    for i in range(n):
        x=-1.9+i*.36;y=-.02-(i)*H/n;m.box(x,-3.5 if lod else y-.34,FZ(0)-.05,x+.40,y,1.42,gst(rg,.78,1.02),.025,.5);m.floor(x,-.05,x+.37,1.42,y)
        if not lod and i:y1=y+H/n-.34;crs(m,-1.9,x+.02 if i<9 else x+.40,y1-H/n,y1,1.39,rg,None,.5,1.0,.4,rg.choice([OLD,ST]),.012)
    crs(m,-1.9,1.74,-3.5,-3.17,1.41,rg,None,.6,1.1,.4,OLD) if not lod else m.box(-1.9,-3.5,.2,1.74,-3.0,1.36,(GRAN,'#8a8070'),0,1)
    for i in range(n-1):x=-1.9+i*.36;y=-.02-i*H/n;m.box(x,-3.4,.1,x+.36,y-.30,1.34,(GRAN,OLD),0,1.2);m.solid(x,-.1,x+.36,1.38,-4,y-.05)
    if not lod: # the high end of the steps
        m.push(0,0,0,-PI/2);[crs(m,.04,1.41,-3.5+k*.352,-3.5+(k+1)*.352-.004,1.95,rg,None,.45,.95,.4,rg.choice([OLD,ST]),.012) for k in range(9)];m.pop()
    damp(m);return m
def gbar(seed,L=7.,W=2.6,n=170): # gravel bank at the foot of the wall, z=0 at the wall, y=0 on the bed
    def g(lod):
        m=Mesh(seed,lod);rg=m.rg;nx,nz=(9,4) if lod else (36,14);X,Z=np.meshgrid(np.linspace(-1,1,nx),np.linspace(0,1,nz),indexing='ij');ed=np.sqrt(np.clip(1-np.abs(X)**2.4,0,1))*(1+.10*np.sin(X*7+seed));hh=lambda x,z:.34*np.clip(1-np.abs(x)**2.6,0,1)*np.clip(1-z**1.7,0,1)
        Y=hh(X,Z)+(0 if lod else .018*np.sin(X*23+Z*9)*np.sin(Z*17));P=np.stack([X*L/2,Y+.02*0-.06,-.15+Z*ed*W],-1);b=len(m.c);m.grid(P,np.stack([X*L/2,Z*W],-1)/2.4,(EARTH2,'#878b8a'),flip=True) if np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]<0 else m.grid(P,np.stack([X*L/2,Z*W],-1)/2.4,(EARTH2,'#878b8a'));c=m.c[-1];y=Y.reshape(-1);c[:,:3]*=(.60+.40*np.clip((y-.03)/.16,0,1))[:,None]
        if not lod:
            O=[];M_=[];C=[]
            while len(O)<n:x,z=rg.uniform(-.97,.97),rg.uniform(0,1.);e=math.sqrt(max(0,1-abs(x)**2.4));O.append((x*L/2,float(hh(x,z))-.05,-.15+z*e*W));s=rg.uniform(.35,1.)**2*2.0+.25;M_.append(rotm(rg.uniform(0,6.28))@np.diag([s*rg.uniform(.9,1.5),s*rg.uniform(.6,1),s]));C.append(lin(rg.choice(['#ffffff','#d8d0c0','#bdb5a4','#e8d8c0','#9c968a']))*rg.uniform(.6,1.1))
            m.scatter(PEBB(),np.array(M_),np.array(O),tint=.15,cols=C);P=[(rg.uniform(-L*.42,L*.42),.18,rg.uniform(0,W*.35)) for _ in range(40)];rows_(m,proto(Gb.wgr,'wgrass'),P,[rotm(rg.uniform(0,6.28))*rg.uniform(.4,1.1) for _ in P],[lin('#e2e6c4')*rg.uniform(.7,1.) for _ in P])
        Zs=[(0,.45,.26),(.45,.75,.14)];[m.floor(-L*.40,a*W,L*.40,b*W,h) for a,b,h in Zs];return m
    return g
def cloth(m,x,z,w,l,y,c,a=0,amp=.05,over=None): # washed cloth spread out
    n=16;U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n+4),indexing='ij');r=m.rg.random(4)*6;Y=y+amp*(.5+.5*np.sin(U*4.3+r[0])*np.sin(V*5.1+r[1]))+amp*.4*np.sin(U*9+V*7+r[2])
    P=np.stack([U*w/2+.02*np.sin(V*6+r[3]),Y,V*l/2+.02*np.sin(U*5)],-1);m.push(x,0,z,a);m.grid(P,np.stack([U*w/2,V*l/2],-1)/.45,(CLOTH,c),flip=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]<0);m.pop()
def heapc(m,x,y,z,r,h,c): # a heap of crumpled cloth
    n=(22,12);A,V=np.meshgrid(np.linspace(0,2*PI,n[0]),np.linspace(0,1,n[1]),indexing='ij');q=m.rg.random(4)*6;w=lambda a,v:1+.10*np.sin(3*a+q[0]+5*v)+.07*np.sin(7*a+q[1]-6*v)+.05*np.sin(11*a+q[2]+9*v);R=r*np.sin((1-V)*PI/2)**.7*w(A,V)*np.where(V>0,1,1);Y=y+h*np.sin(V*PI/2)*(1+.16*np.sin(5*A+q[3]+7*V)*(V<1));P=np.stack([x+R*np.cos(A),Y,z+R*np.sin(A)],-1);P[-1]=P[0];m.grid(P,np.stack([A*r,V*h],-1)/.45,(CLOTH,c),flip=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])@(P[0,0]-np.array([x,y,z]))<0,cu=True)
def wsh(lod): # a place to wash: flat stones at the edge of the water, tubs, baskets, cloth laid on the stones. z=0 at the wall, y=0 on the bed
    m=Mesh(1318,lod);rg=m.rg;S_=[(-1.7,1.9,.95,.62),(-.35,2.15,1.05,.60),(1.15,1.95,.90,.66),(2.3,1.3,.8,.6)]
    for i,(x,z,w,d) in enumerate(S_):m.push(x,0,z,rg.normal(0,.15),rg.normal(0,.03),rg.normal(0,.03));Hu.rock(m,rg,0,-.12,0,w*.56,.40,d*.60,gst(rg,.72,.95),seed=11+i,amp=.10,n=20 if not lod else 8,flat=.24);m.floor(-w/2,-d/2,w/2,d/2,.24);m.pop()
    if lod:m.box(-.9,.2,.6,.4,.45,1.2,(CLOTH,'#d8d2c0'),0,1);return m
    [Go.basket(m,x,z,.30,.24,.20) or heapc(m,x,.40,z,.27,.17,c) for x,z,c in((-1.05,1.15,'#e9e4d6'),(.45,1.2,'#d8d6cc'),(1.85,.75,'#7e90a4'))]
    m.lathe([(.0,.03),(.26,.03),(.29,.26),(.32,.26),(.29,.0),(0,.0)],(PLANK,'#a58a66'),20,.2,.16,.55);m.lathe([(.28,.20),(0,.20)],(GLAZE,'#3a4640'),16,.2,.16,.55) # tub
    [cloth(m,x,z,.58,.44,.262,['#e6e2d4','#dcd6c4','#8fa0b2'][i],(.3*i-.2),.055) for i,(x,z) in enumerate(((-1.62,1.92),(-.30,2.16),(1.18,1.96)))] # wet cloth on the stones
    for x,z,a in((2.25,1.3,.4),(-2.35,1.5,-.5)):m.push(x,.27 if x>0 else .12,z,a);m.box(-.055,0,-.05,.055,.045,.26,(FINE,'#b89468'),.012);m.tube([[0,.022,-.05],[0,.022,-.24]],.017,(FINE,'#b89468'),7);m.pop()
    for i,(x,z,w,l,c,a) in enumerate(((-3.3,.75,.62,1.7,'#ece8dc',.1),(-2.55,.7,.55,1.5,'#e4dfd0',-.12),(3.4,.7,.66,1.8,'#e8e4d8',.06))):cloth(m,x,z,w,l,.20,c,a,.05)
    return m
def dry(lod): # washing on a rope between forked poles
    m=Mesh(1319,lod);rg=m.rg;L=5.4;P=[(-L/2,2.0),(0,1.9),(L/2,2.0)]
    for x,h in P:m.tube([[x+.05,-.3,.04],[x,h*.5,0],[x,h,0]],[.030,.026,.02],LOG,6);m.tube([[x,h-.16,0],[x+.09,h+.06,.02]],.012,LOG,5);m.solid(x-.04,-.04,x+.04,.04,-1,1.8)
    R=[]
    for (a,h),(b,k) in zip(P[:-1],P[1:]):t=np.linspace(0,1,9);R+=[[a+(b-a)*u,h+(k-h)*u-.20*math.sin(u*PI),0] for u in t[:-1]]
    R.append([P[-1][0],P[-1][1],0]);m.tube(R,.007,RP,4);R=np.array(R);x=-L/2+.25;C=['#efece2','#e6e2d6','#f0ece0','#9fb0bf','#e9e5da','#d9c7a0','#efeade','#b8c4a8']
    k=0
    while x<L/2-.5:
        w=rg.uniform(.42,.85);h=rg.uniform(.75,1.35);n,q=(9,8) if not lod else (3,3);U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,q),indexing='ij');yy=np.interp(x+U*w,R[:,0],R[:,1]);s=.045*np.sin(U*11+k)*V+.03*np.sin(U*5+V*3+k*2)*V
        P_=np.stack([x+U*w,yy-V*h,s+.012],-1);U_=np.stack([U*w,V*h],-1)/.45;m.grid(P_,U_,(CLOTH,C[k%8]),flip=False);m.grid(P_-[0,0,.008],U_,(CLOTH,C[k%8]),flip=True);x+=w+rg.uniform(.05,.22);k+=1
    return m
# ---- pictures for sale
PIC=['p:plum','p:bamb','p:orch','p:chry','p:carp','p:cran','p:tigr'];PIS=['p:roos','p:lotu','p:quai'];OLDP=['peo0','peo1','peo2','peo3','cha0','cha1','cha2','cha3','mun0','mun1','mun2','mun3','ink0','ink1','ink2','ink3']
def pict(m,x,y,z,w,k,rg,sc=False,tilt=0): # sheet or scroll hanging from y; k: key; the paper bellies a little
    if k in AR:u0,v0,u1,v1=AR[k];h=w*((v1-v0)*1036)/((u1-u0)*2048);mt=HART
    else:q=__import__('json').load(open(ROOT+'/jongno/data/art.json'))[k];u0,v0,u1,v1=q[0]/4096,q[1]/4096,(q[0]+q[2])/4096,(q[1]+q[3])/4096;h=w*q[3]/q[2];mt=ART
    m.push(x,y,z,rg.normal(0,.03),tilt);n=1 if m.lod else 5;b=rg.uniform(.010,.035);H=h+(.26 if sc else 0);bd=.05 if sc else 0;V=np.linspace(0,1,n+1);zz=lambda v:b*math.sin(v*2.6+.3)
    def sheet(xa,xb,ya,yb,dz,mat,uv,fl=False):
        P=np.array([[[xx,ya+(yb-ya)*v,zz((ya+(yb-ya)*v)/-H)+dz] for v in V] for xx in(xa,xb)]);U=np.array([[[uv[0] if i==0 else uv[2],uv[1]+(uv[3]-uv[1])*v] for v in V] for i in(0,1)]);m.grid(P,U,mat,flip=fl)
    t=-.16 if sc else 0;sheet(-w/2,w/2,t-h,t,.004,(mt,'#ffffff'),(u0,v1,u1,v0));sheet(-w/2-bd,w/2+bd,-H,0,-.003,(HANJI,'#e6dcc0'),(0,0,w/1.2,H/1.2),True)
    if sc:c=(CLOTH,['#3c566a','#7a6a48','#5a4a5c'][int(rg.integers(3))]);sheet(-w/2-bd,w/2+bd,-H,0,.0,c,(0,0,w/.45,H/.45));[m.tube([[-w/2-bd-e,yy,zz(-yy/H)],[w/2+bd+e,yy,zz(-yy/H)]],r,(FINE,'#4a2c1c'),6) for yy,r,e in((0,.010,.01),(-H,.018,.045))];m.tube([[-w*.25,0,0],[0,.13,-.01],[w*.25,0,0]],.003,RP,4)
    elif not m.lod:[m.box(xx-.008,-.05,-.008,xx+.008,.012,.016,(PLANK,'#c0a070'),.002) for xx in(-w*.38,w*.38)] # split pegs
    m.pop();return H
def prow(seed,seq,low=()): # a rope between poles tied to three posts of the rail, 3.86 m long. z=0 is the line of the rail
    def g(lod):
        m=Mesh(seed,lod);rg=m.rg;X=(-1.93,0,1.93)
        for x in X:m.tube([[x+.03,.0,.19],[x,1.2,.20],[x+rg.normal(0,.015),2.22,.21]],[.024,.02,.014],(FINE,'#a89a5c'),7);[m.box(*e,RP,0,1) for yy in(.50,.525,.55,.90,.925) for e in((x-.165,yy,-.165,x+.165,yy+.013,-.152),(x-.165,yy,.152,x+.165,yy+.013,.225),(x-.165,yy,-.165,x-.152,yy+.013,.165),(x+.152,yy,-.165,x+.165,yy+.013,.165))] if not lod else 0
        f=lambda x:2.12-.07*math.sin(((x+1.93)%1.93)/1.93*PI);m.tube([[x,f(x),.215] for x in np.linspace(-1.96,1.96,17)],.0055,RP,4);x=-1.86
        for k,w,sc in seq:x+=w/2+(.055 if sc else .0);pict(m,x,f(x)+(-.12 if sc else .0),.225,w,k,rg,sc);x+=w/2+(.055 if sc else 0)+rg.uniform(.02,.06)
        for k,xx,w in low:pict(m,xx,.975,.115,w,k,rg,False,-.03)
        for c in m.c:0
        return m
    return g
pca=prow(1321,(('p:tigr',.52,0),('p:cran',.50,0),('p:carp',.52,0),('p:plum',.42,1),('p:bamb',.42,1),('p:roos',.60,0)))
pcb=prow(1322,(('p:chry',.50,0),('p:orch',.42,1),('peo1',.42,0),('peo2',.42,0),('peo3',.42,0),('cha1',.42,0),('cha2',.42,0),('p:lotu',.52,0)))
pcc=prow(1323,(('mun0',.42,0),('mun1',.42,0),('mun2',.42,0),('mun3',.42,0),('p:quai',.58,0),('ink1',.40,1),('p:tigr',.50,0)))
def scr2(lod,seed=1324,keys=('peo0','peo1','peo2','peo3','peo1','peo2')): # finished folding screens stood up for sale
    m=Mesh(seed,lod);Na.pscreen(m,0,0,.03,list(keys),.44,1.72,0);return m
def rolls(m,x,z,y,n,rg,a=0): # scrolls rolled up and tied
    m.push(x,y,z,a)
    for i in range(n):k=i%5;j=i//5;c=lin(rg.choice(['#e8dcb8','#d8c8a0','#efe6cc']));m.push(k*.075+j*.037-.15,.034+j*.062,rg.normal(0,.03),rg.normal(0,.04));m.tube([[0,0,-.30],[0,0,.30]],.033,(HANJI,c),9);[m.tube([[0,0,s*.30],[0,0,s*.335]],.014,(FINE,'#4a2c1c'),6) for s in(1,-1)];m.tube([[0,0,-.012],[0,0,.012]],.0345,(CLOTH,rg.choice(['#8c2c2c','#2f4f78'])),9,cap=False);m.pop()
    m.pop()
def msh(lod): # a picture seller's mat: sheets under stones, rolled scrolls, a cash string, a pipe
    m=Mesh(1325,lod);rg=m.rg;m.box(-1.5,0,-.75,1.5,.014,.75,(MAT,'#c4ad74'),.003,.4)
    if lod:m.box(-1.2,.01,-.5,1.2,.05,.5,(HANJI,'#e0d4b0'),0,1);return m
    for i,(k,x,z,a) in enumerate((('p:roos',-1.12,.28,.05),('p:lotu',-.55,.30,-.04),('p:quai',.0,.28,.03),('p:orch',.55,.12,-.05))):
        u0,v0,u1,v1=AR[k];w=.48;h=w*((v1-v0)*1036)/((u1-u0)*2048);m.push(x,.022+.001*i,z,a,-PI/2);m.box(-w/2-.02,-h/2-.02,-.006,w/2+.02,h/2+.02,-.001,(HANJI,'#e4dabc'),0,1);art(m,[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],k,seg=9);m.pop();[m.lathe([(0,-.022),(.03,-.015),(.04,0),(.03,.018),(0,.022)],(GRAN,'#8d877a'),8,x+s*.2,.045,z+h*.42*q) for s,q in((1,-1),(-1,1))]
    rolls(m,1.12,-.1,.014,14,rg,.1);rolls(m,-.9,-.45,.014,9,rg,PI/2);Go.pipe(m,.2,.02,-.5,.3);[m.box(.55+.02*i,.014+.012*i,-.62,.95+.02*i,.026+.012*i,-.36,(HANJI,'#e8dec2'),.002) for i in range(6)];return m
# ---- shops beside Gwangtonggyo
def f_pi(m,X,Z,b): # pictures and writing
    rg=m.rg;zb=Z[0]+.14;P=['p:cran','p:tigr','p:plum','p:bamb','p:chry','p:carp','p:orch'];[pict(m,X[0]+.55+i*.78,b+2.12,zb,.46,k,rg,True) for i,k in enumerate(P)];Na.pscreen(m,X[0]+1.35,Z[1]-1.55,b,['cha0','cha1','cha2','cha3'],.42,1.5,.15);bench(m,X[1]-.1,X[2]+.6,1.0,1.75,.30,b)
    for i,k in enumerate(('p:roos','p:quai','p:lotu')):w=.44;u0,v0,u1,v1=AR[k];h=w*((v1-v0)*1036)/((u1-u0)*2048);m.push(X[1]+.25+i*.56,b+.304,1.38,rg.normal(0,.05),-PI/2);art(m,[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],k,seg=9);m.pop()
    rolls(m,X[2]+.35,1.35,b+.30,15,rg,.0);z=-.35;m.box(X[1]+.2,b,z-.45,X[1]+1.7,b+.03,z+.45,(CLOTH,'#c8c0a8'),.008);m.push(X[1]+.95,b+.034,z,0,-PI/2);u0,v0,u1,v1=AR['p:cran'];art(m,[-.27,-.42,0],[.27,-.42,0],[.27,.42,0],[-.27,.42,0],'p:cran',seg=9);m.pop() # the painter's sheet, dishes of colour, brushes
    for i,c in enumerate(('#b03a2c','#2c5a78','#3f6a48','#d8b04a','#1c1a18','#eae4d4')):x=X[1]+.32+(i%3)*.16;zz=z-.30+.18*(i//3)*0+.60*(i//3);m.lathe([(0,.02),(.045,.022),(.06,.045),(.065,.045),(.05,.0),(0,0)],(GLAZE,'#e4e2d8'),12,X[1]+1.42+.0*x,b+.03,z-.36+i*.14);m.lathe([(.043,.026),(0,.027)],(GLAZE,c),10,X[1]+1.42,b+.03,z-.36+i*.14)
    m.lathe([(.05,0),(.055,.14),(.048,.14),(0,.02)],(GLAZE,'#c8d4c8'),12,X[1]+.30,b+.03,z+.30);[m.tube([[X[1]+.30+.02*math.cos(i),b+.06,z+.30+.02*math.sin(i)],[X[1]+.30+.06*math.cos(i),b+.34,z+.30+.05*math.sin(i)]],.005,(FINE,'#c8a468'),5) for i in range(6)];Go.cushion(m,X[1]+.95,z-.95,'#6a7a5a')
    Go.desk(m,X[2]+1.3,-.4,0,b);Go.cushion(m,X[2]+1.3,-1.15,'#6a3a4c')
def f_bk(m,X,Z,b): # books, bought, sold and lent
    zb=Z[0]+.42;[Na.bookrack(m,X[i]+1.2,zb,b,0,2.0,1.8,5) for i in range(3)];bench(m,X[0]+.2,X[2]-.2,.75,1.85,.30,b)
    for i in range(17):Hs.book(m,X[0]+.42+(i%9)*.48,b+.30,1.02+.42*(i//9),0,int(m.rg.integers(4,13)))
    [Hs.book(m,X[2]+.4+i*.3,b,.4,.1*i,int(m.rg.integers(10,22))) for i in range(5)];Go.desk(m,X[2]+1.2,-.4,0,b);Go.cushion(m,X[2]+1.2,-1.1,'#4a5a72');m.push(X[1]+.1,b+.306,1.62,.1);m.pop()
def f_pa(m,X,Z,b): # paper, brushes and ink
    zb=Z[0]+.38;Go.shelf(m,X[0]+.15,X[3]-.2,zb-.26,zb+.22,[b+.10,b+.62,b+1.14,b+1.66],b,b+2.0);pq=proto(Go.paperst,'paperst');rg=m.rg;O=[(X[0]+.55+i*.62,b+.115+j*.52+k*.086,zb) for i in range(11) for j in range(4) for k in range(int(rg.integers(2,5)))];rows_(m,pq,O,[rotm(rg.normal(0,.04)) for _ in O],[lin(rg.choice(['#f2ead2','#e8dcb8','#f4efe0','#d8c8a0','#c9d2b8']))*rg.uniform(.9,1.05) for _ in O])
    bench(m,X[0]+.2,X[3]-.3,.9,1.8,.32,b);O=[(X[0]+.6+i*.64,b+.32+k*.086,1.35) for i in range(6) for k in range(int(rg.integers(1,4)))];rows_(m,pq,O,[rotm(rg.normal(0,.05)) for _ in O],[lin(rg.choice(['#f2ead2','#e8dcb8','#c8a0a0','#a8b8c8']))*rg.uniform(.9,1.05) for _ in O])
    for j in range(3): # brushes in stands, sticks of ink
        x=X[2]+.45+j*.32;m.lathe([(.055,0),(.06,.15),(.052,.15),(0,.02)],(FINE,'#a8824c'),12,x,b+.32,1.15);[m.tube([[x+.02*math.cos(i*1.3),b+.36,1.15+.02*math.sin(i*1.3)],[x+.06*math.cos(i*1.3),b+.60,1.15+.055*math.sin(i*1.3)]],.0055,(FINE,'#d8b878'),5) or m.lathe([(0,.055),(.007,.02),(.0075,0)],(CLOTH,'#e8e0d0'),6,x+.064*math.cos(i*1.3),b+.60,1.15+.058*math.sin(i*1.3)) for i in range(7)]
    [m.box(X[2]+.35+.075*(i%8),b+.32,1.45+.12*(i//8),X[2]+.41+.075*(i%8),b+.345,1.55+.12*(i//8),(GLAZE,'#1a1816'),.003) for i in range(16)];Go.desk(m,X[1]+.2,-.4,0,b);Go.cushion(m,X[1]+.2,-1.05,'#6a7a8a')
def f_md(m,X,Z,b): # medicines: a chest of small drawers, bundles under the ceiling, a chopping knife, a pestle
    rg=m.rg;zb=Z[0]+.38;w=(FINE,'#7a4a2c')
    for i in(0,1):
        x0=X[i]+.18;x1=X[i+1]-.12;m.box(x0,b,zb-.22,x1,b+1.72,zb+.20,w,.008,.6);nx=8
        for j in range(7):
            for k in range(nx):a=x0+.03+(x1-x0-.06)*k/nx;c=x0+.03+(x1-x0-.06)*(k+1)/nx;y=b+.10+j*.225;m.box(a+.008,y,zb+.20,c-.008,y+.205,zb+.215,(FINE,lin('#9a6238')*rg.uniform(.85,1.1)),.004,.5);m.lathe([(0,.022),(.012,.018),(.008,0)],(BRONZE,'#c8a050'),6,(a+c)/2,y+.07,zb+.222) if 0 else m.box((a+c)/2-.012,y+.06,zb+.215,(a+c)/2+.012,y+.085,zb+.228,(BRONZE,'#c8a050'),.003);m.box((a+c)/2-.028,y+.12,zb+.215,(a+c)/2+.028,y+.185,zb+.217,(HANJI,'#e8dcc0'),0,1)
    m.tube([[X[0]+.1,b+2.08,.2],[X[3]-.2,b+2.08,.2]],.022,LOG,6);P=np.arange(X[0]+.3,X[3]-.4,.30);tl=proto(Do.tleaf,'tleaf') if 0 else None
    for i,x in enumerate(P):c=['#8a7a4c','#a88a5c','#6e6a44','#b09a70'][i%4];h=rg.uniform(.28,.5);m.tube([[x,b+2.06,.2],[x,b+2.0,.2]],.004,RP,4);m.lathe([(0,0),(.03,-.02),(.075,-h*.5),(.085,-h),(0,-h*.96)][::-1],(MAT,c),9,x,b+2.0,.2,wob=.15)
    bench(m,X[0]+.2,X[2]-.2,1.0,1.85,.32,b);[heapb(m,X[0]+.5+(i%7)*.62,1.22+.38*(i//7),.21,.10,b+.32,c,MAT) for i,c in enumerate(('#8a5a34','#c8b088','#5a4a30','#b86a4a','#a8a070','#e0d0b0','#6a3a2c','#9a8a5c','#caa060','#786048','#a87850','#d8c8a0','#5a6a44','#b89a78'))]
    x=X[2]+.75;m.box(x-.38,b,.65,x+.38,b+.14,.95,(PLANK,'#8a6a48'),.01);m.poly([(x-.34,b+.16),(x+.30,b+.26),(x+.31,b+.36),(x-.30,b+.25)],.010,(BRONZE,'#8a8c90')) if 0 else m.box(x-.32,b+.15,.795,x+.30,b+.25,.805,(BRONZE,'#8c8e92'),.002);m.tube([[x+.30,b+.21,.80],[x+.52,b+.30,.80]],.02,LOG,7);m.lathe([(0,.05),(.10,.06),(.15,.22),(.18,.22),(.13,.03),(.12,0),(0,0)],(BRONZE,'#a89060'),16,x+.8,b,.9);m.tube([[x+.8,b+.10,.9],[x+.9,b+.42,.96]],.022,(BRONZE,'#a89060'),7);Go.desk(m,X[2]+1.2,-.5,0,b);Go.cushion(m,X[2]+1.2,-1.2,'#6a7a5a');[m.box(X[2]+.5+.16*i,b,1.4,X[2]+.62+.16*i,b+.05,1.52,(HANJI,'#e8dcc0'),.004) for i in range(8)]
def fan(m,x,y,z,r,c,a=0,b=0,rib=11): # folding fan, open, facing +z, its pivot at the foot
    m.push(x,y,z,a,b);t=np.linspace(-1.12,1.12,rib*2+1);e=np.where(np.arange(len(t))%2,.006,-.004)
    G=np.stack([np.stack([np.sin(t)*q,np.cos(t)*q,e*(q/r)+.002],-1) for q in(r*.42,r*.72,r)],1);U=np.stack([np.stack([t*r,np.full(len(t),q)],-1) for q in(r*.42,r*.72,r)],1);m.grid(G,U/1.2,(HANJI,c),flip=True) if np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[2]<0 else m.grid(G,U/1.2,(HANJI,c));m.grid(G-[0,0,.004],U/1.2,(HANJI,c),flip=not(np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[2]<0));[m.beam([0,0,0],[math.sin(q)*r*.46,math.cos(q)*r*.46,0],.008,.003,(FINE,'#b88c50'),bv=0) for q in t[::2]];m.pop()
def f_fn(m,X,Z,b): # fans for the summer, hats of oiled paper, combs
    rg=m.rg;C=['#f2ead2','#efe6cc','#c84a3a','#3c6a8a','#f4efe0','#d8b45a','#4a7a5a'];z=Z[0]+.13
    [fan(m,X[0]+.5+i*.62,b+.95+j*.62,z+.03,.30,C[(i*3+j)%7]) for i in range(11) for j in range(2)];bench(m,X[0]+.2,X[3]-.3,.85,1.85,.32,b)
    [fan(m,X[0]+.55+i*.66,b+.335,1.45,.29,C[(i*2+1)%7],0,-PI/2+.10) for i in range(6)];[m.tube([[X[2]+.4+.05*(i%14),b+.345+.03*(i//14),1.0],[X[2]+.4+.05*(i%14),b+.345+.03*(i//14),1.33]],.017,(FINE,'#b88c50'),6) for i in range(34)]
    for i in range(4):x=X[2]+.5+i*.42;m.lathe([(0,0),(.15,.005),(.155,.02),(0,.022)],(HANJI,C[i]),16,x,b+.33,1.62)
    Go.desk(m,X[1]+.4,-.4,0,b);Go.cushion(m,X[1]+.4,-1.1,'#7a4a4a');Go.chest(m,X[2]+1.8,-1.,-.3,b);[m.lathe([(.23,0),(.19,.09),(.10,.24),(0,.33)][::-1],(HANJI,'#c8a860'),14,X[0]+.5+i*.5,b+.0,-.9) for i in range(3)]
pba=tr(1331,f_pi,'書畫');pbb=tr(1332,f_bk,'冊肆');pbc=tr(1333,f_pa,'紙物');pbd=tr(1334,f_md,'藥局');pbe=tr(1335,f_fn,'扇子')
def dre(lod): # silt lifted out of the bed, with the tools and the carrying frames
    m=Mesh(1341,lod);rg=m.rg;n=(9,7) if lod else (30,22);U,V=np.meshgrid(np.linspace(-1,1,n[0]),np.linspace(-1,1,n[1]),indexing='ij');r=np.sqrt(U**2+V**2);Y=np.clip(1-r**1.5,0,1)*(1.05+.12*np.sin(U*5)*np.sin(V*4+1))+(0 if lod else .03*np.sin(U*19)*np.sin(V*17));P=np.stack([U*2.2,Y-.05,V*1.5],-1);m.grid(P,np.stack([U*2.2,V*1.5],-1)/2.4,(EARTH2,'#6e6350'),flip=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]<0);m.solid(-1.4,-.9,1.4,.9,-1,.75)
    if lod:return m
    O=[(rg.normal(0,.9),0,rg.normal(0,.62)) for _ in range(60)];O=[(x,max(0,1-math.hypot(x/2.2,z/1.5)**1.5)*1.05-.07,z) for x,_,z in O];m.scatter(PEBB(),np.array([rotm(rg.uniform(0,6.28),rg.uniform(-.4,.4))*rg.uniform(.5,1.8) for _ in O]),np.array(O),tint=.2)
    for x,z,a in((1.5,1.2,.5),(-1.4,1.25,-.4)):m.push(x,.03,z,a,-.95);m.tube([[0,0,0],[0,1.35,0]],.019,LOG,7);m.poly([(-.11,-.26),(-.02,-.31),(.02,-.31),(.11,-.26),(.12,.0),(-.12,0)],.018,(BRONZE,'#6a6a6c'),.003);m.pop() # shovels
    for x,z in((2.5,.3),(2.7,1.0),(-2.6,.6)):Go.basket(m,x,z,.30,.22,0,(EARTH2,'#6e6350') if z<.9 else None)
    m.push(-2.2,0,-1.3,.6,-.25);[m.tube([[s*.16,0,0],[s*.10,1.05,0]],.022,LOG,7) for s in(1,-1)];[m.tube([[-.2,y,0],[.2,y,0]],.014,LOG,6) for y in(.35,.62,.9)];[m.tube([[s*.13,.35,0],[s*.15,.40,.42]],.016,LOG,6) for s in(1,-1)];m.pop();m.push(-2.2,0,-1.3,.6);m.tube([[0,0,-.42],[0,.72,-.12]],.015,LOG,6);m.pop();return m
def stm(lod): # where the storyteller sits: a mat, a book, a fan, coins in a bowl
    m=Mesh(1342,lod);m.box(-.85,0,-.6,.85,.014,.6,(MAT,'#c0a468'),.003,.4)
    if lod:return m
    Hs.book(m,.42,.014,.05,.3,3);m.lathe([(0,.012),(.05,.014),(.085,.055),(.09,.055),(.06,.0),(0,0)],(BRONZE,'#d8b060'),16,-.45,.014,.38);[m.lathe([(0,.004),(.012,.004),(.012,0)],(BRONZE,'#b08a4c'),8,-.45+.03*math.cos(i),.03+.003*i,.38+.03*math.sin(i)) for i in range(6)];fan(m,.62,.03,.34,.24,'#efe6cc',.4,-PI/2+.08);return m
KIND=dict(gwt=gwt,sup=sup,bra=bra,brb=brb,brc=brc,gau=gau,ema=ban(1311),emb=ban(1312),emc=ban(1313,drain=True),ems=ems,gba=gbar(1316),gbb=gbar(1317,9.,3.2,210),wsh=wsh,dry=dry,pca=pca,pcb=pcb,pcc=pcc,sca=scr2,scb=lambda l:scr2(l,1326,('cha0','cha1','cha2','cha3','cha1','cha0')),msh=msh,pba=pba,pbb=pbb,pbc=pbc,pbd=pbd,pbe=pbe,dre=dre,stm=stm)
RNG={'pba','pbb','pbc','pbd','pbe'};GOODS=Do.GOODS+('paperst','pebb')
def build(kind='gwt',lod=0):
    if kind not in KIND:return Do.build(kind,lod)
    m=KIND[kind](lod)
    if kind in RNG:
        plain(m)
        for c in m.c+[q[1][3] for q in m.inst if q[0] not in KP and q[0] not in GOODS]:Yu.bare(c)
        for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
        for i,(pn,ar,M,o,cc) in enumerate(m.inst):
            if pn in KP or pn in GOODS or pn in('pbrick','gplate'):continue
            p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_n',(p,n,u,c,t),M,o,cc)
    elif kind in('dre','stm','msh','wsh'):weather(m)
    return m
