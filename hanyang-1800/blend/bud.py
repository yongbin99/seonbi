import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))
# The seated figures of the temples -> blend/bud.npz. Each is a smooth volume (rounded bodies run into one another, folds and curls pressed in) cut out as a surface and thinned. Unit: 1 = seat to crown.
# ami teaching Buddha; sak Buddha touching the earth; bos Bodhisattva with room for a crown; jij Ksitigarbha, shaven, a jewel in the hand; gwa the same trunk as bos with the hands joined, for the thousand arms; kin king of the other world, seated on a chair, a tablet in his hands
# usage: python3 blend/bud.py [names]
import numpy as np,sys
from skimage.measure import marching_cubes
import fast_simplification as fs
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cap(p,a,b,r0,r1=None,sz=1.):
    r1=r0 if r1 is None else r1;a=np.array(a,float);b=np.array(b,float);s=np.array([1,1,1/sz]);q=(p-a)*s;d=(b-a)*s;t=np.clip(q@d/(d@d),0,1);return np.sqrt(((q-t[...,None]*d)**2).sum(-1))-(r0+(r1-r0)*t)
def ell(p,c,r):q=(p-np.array(c))/np.array(r);l=np.sqrt((q*q).sum(-1));return (l-1)*min(r)*np.clip(l,.6,1.4)
def hand(p,w,f,n,s=1.): # wrist, direction of the fingers, the way the palm looks; thumb on the side n x f * s
    w,f,n=[np.array(v,float) for v in(w,f,n)];f/=np.linalg.norm(f);n-=f*(n@f);n/=np.linalg.norm(n);t=np.cross(f,n)*s;d=ell_(p,w+f*.040,f,t,n,(.040,.030,.014))
    for i in range(4):q=(i-1.5)*.0145;a=w+f*.066+t*q;L=.046-.006*abs(i-1.2);b=a+f*L*.62+n*.004;c=b+f*L*.40+n*.010;d=su(d,np.minimum(cap(p,a,b,.0078,.0072),cap(p,b,c,.0072,.0058)),.006)
    a=w+f*.022+t*.026;b=a+f*.022+t*.016+n*.008;return su(d,np.minimum(cap(p,a,b,.0095,.008),cap(p,b,b+f*.022+n*.004,.008,.006)),.008)
def ell_(p,c,f,t,n,r):q=p-c;l=np.sqrt((q@f/r[0])**2+(q@t/r[1])**2+(q@n/r[2])**2);return (l-1)*r[2]*np.clip(l,.6,1.4)
def face(p,kind,y=.775):
    h=ell(p,(0,y+.012,0),(.088,.100,.096));h=su(h,ell(p,(0,y-.045,.018),(.062,.062,.070)),.05);q=p.copy();q[...,0]=np.abs(q[...,0])
    h=su(h,cap(q,(0,y+.018,.092),(0,y-.020,.109),.0055,.0115),.010);h=np.minimum(h,cap(q,(.010,y-.022,.100),(.011,y-.022,.099),.006)+.0) # nose
    h=su(h,cap(q,(0,y-.0475,.093),(.019,y-.045,.086),.0062,.0028),.005);h=su(h,cap(q,(0,y-.058,.090),(.013,y-.056,.085),.0066,.0035),.005);h=su(h,ell(p,(0,y-.084,.066),(.024,.018,.022)),.02)
    h=su(h,cap(q,(.016,y+.006,.083),(.052,y+.008,.068),.0095,.0075),.008);l=np.abs(q[...,1]-(y-.001+.10*(q[...,0]-.034)**2*8))<.0026;h=h+.0030*(l&(q[...,0]>.016)&(q[...,0]<.056)&(p[...,2]>.05)) # lids and the slit of the eyes
    h=su(h,cap(q,(.014,y+.031,.088),(.056,y+.026,.064),.0030,.0015),.006);h=su(h,ell(q,(.045,y-.030,.062),(.030,.028,.026)),.03)
    e=np.minimum(cap(q,(.091,y+.030,-.006),(.089,y-.062,.006),.013,.011,.9),9);h=su(h,e,.008)
    if kind!='jij' and kind!='kin':
        hr=ell(p,(0,y+.024,-.008),(.097,.098,.101));line=y+.055-.30*np.maximum(0,.02-p[...,2])-.9*np.abs(p[...,0])**2*3;m=p[...,1]>line-.25*np.maximum(0,.055-p[...,2]);ph=np.arctan2(p[...,0],p[...,2])
        if kind in('ami','sak'):
            u=su(hr,ell(p,(0,y+.108,-.012),(.062,.040,.062)),.030);yy=p[...,1]/.0155;r=np.floor(yy);bump=.0045*np.clip(np.sin(yy*np.pi%np.pi)*np.abs(np.sin(ph*17+r*np.pi/2)),0,1)**.6;hr=u-bump
            h=np.where(m,np.minimum(h,hr),h);h=np.minimum(h,ell(p,(0,y+.145,-.012),(.016,.016,.016)));h=np.minimum(h,ell(p,(0,y+.100,.048),(.013,.012,.010)))
        else:h=np.where(m,np.minimum(h,hr-.0016*np.sin(ph*40)),h);h=su(h,cap(p,(0,y+.10,-.01),(0,y+.165,-.01),.034,.022),.02);h=np.minimum(h,np.minimum(cap(q,(.092,y-.02,-.02),(.150,.60,-.01),.013,.016),cap(q,(.150,.60,-.01),(.180,.50,.055),.016,.007)))
    return h
HS=1.26;HP=np.array([0,.700,.022]);TL=.15 # size of the head, its middle, how far it is bent forward
def inhead(p):q=(p-HP)/HS;c,t=np.cos(TL),np.sin(TL);return np.stack([q[...,0],q[...,1]*c+q[...,2]*t+.775,-q[...,1]*t+q[...,2]*c],-1)
def outhead(q):q=np.asarray(q,float)-[0,.775,0];c,t=np.cos(TL),np.sin(TL);return np.stack([q[...,0],q[...,1]*c-q[...,2]*t,q[...,1]*t+q[...,2]*c],-1)*HS+HP
def head(p,kind):return su(face(inhead(p),kind)*HS,cap(p,(0,.50,-.015),(0,.625,.006),.062,.056),.02)
def trunk(p):b=cap(p,(0,.13,-.03),(0,.40,-.015),.158,.150,.80);b=su(b,cap(p,(-.150,.490,-.012),(.150,.490,-.012),.070,None,.9),.09);return su(b,cap(p,(0,.50,-.01),(0,.60,.004),.062,.054),.035)
def seat(p): # crossed legs under a robe
    q=p.copy();q[...,0]=np.abs(q[...,0]);l=cap(q,(.09,.105,-.03),(.325,.083,.095),.100,.078);l=su(l,cap(p,(.335,.080,.10),(-.08,.078,.225),.076,.056),.05);l=su(l,cap(p,(-.335,.080,.10),(.06,.108,.205),.076,.050),.05);return su(su(trunk(p),l,.07),ell(p,(0,.030,.12),(.30,.042,.19)),.05)
SH=(.195,.478,-.012);EL=(.258,.290,.015)
def arms(p,kind):
    m=lambda v,s:(v[0]*s,v[1],v[2]);L=lambda x,y,z:(x,y,z)
    if kind=='ami':R=[(-1,(-.205,.372,.165)),(1,(.130,.215,.190))];H=[((-.196,.392,.187),(.05,1,.12),(.10,-.10,1),-1),((.112,.208,.215),(-.75,.10,.62),(0,1,.18),1)]
    elif kind=='sak':R=[(-1,(-.268,.205,.185)),(1,(.085,.195,.190))];H=[((-.268,.196,.203),(.10,-1,.34),(0,-.28,-1),-1),((.066,.190,.205),(-1,.02,.22),(0,1,.10),1)]
    elif kind=='jij':R=[(-1,(-.165,.262,.190)),(1,(.150,.262,.190))];H=[((-.140,.264,.208),(.9,.10,.40),(0,1,.1),-1),((.125,.264,.208),(-.9,.10,.40),(0,1,.1),1)]
    elif kind=='bos':R=[(-1,(-.185,.258,.190)),(1,(.215,.372,.165))];H=[((-.165,.260,.212),(.75,.12,.62),(0,1,.18),-1),((.206,.392,.187),(-.05,1,.12),(-.10,-.10,1),1)]
    else:R=[(-1,(-.075,.375,.172)),(1,(.075,.375,.172))];H=[((-.045,.396,.190),(.34,1,.10),(1,-.3,.0),-1),((.045,.396,.190),(-.34,1,.10),(-1,-.3,.0),1)]
    s=9.
    for g,e in R:
        a=np.array(m(EL,g));e=np.array(e);u=su(cap(p,m(SH,g),a,.068,.066),cap(p,a,e,.060,.046),.03);u=su(u,cap(p,a*.6+e*.4+[0,-.02,0],a*.25+e*.75+[g*.015,-.115,-.02],.046,.050),.05);u=su(u,cap(p,a+[-g*.02,-.02,0],a+[g*.012,-.155,.055],.052,.066),.05) # the wide sleeve falls over the thigh
        u=su(u,cap(p,a*.3+e*.7,e+[0,-.020,-.004],.050,.040),.02);s=su(s,u,.01) if np.ndim(s) else u
    return s,np.minimum.reduce([hand(p,*q) for q in H])
def king(p): # on a chair: knees forward, robe to the floor, tablet held before the breast
    q=p.copy();q[...,0]=np.abs(q[...,0]);b=su(trunk(p),cap(q,(.075,.10,-.02),(.115,.085,.225),.088,.076),.06);b=su(b,cap(q,(.115,.06,.235),(.120,-.24,.255),.078,.100,1.1),.05);b=su(b,cap(p,(0,.02,.20),(0,-.25,.20),.09,.12),.08)
    s=cap(q,(.19,.475,-.02),(.245,.300,.030),.066,.068);s=su(s,cap(q,(.245,.300,.030),(.060,.355,.190),.064,.062),.03);s=su(s,cap(q,(.19,.29,.10),(.16,.10,.16),.052,.052),.05)
    return su(b,s,.015),np.minimum(cap(q,(.045,.357,.205),(.006,.380,.228),.022,.018),np.maximum(np.maximum(np.abs(p[...,0])-.021,np.abs(p[...,2]-(.240-.050*(p[...,1]-.34)))-.005),np.abs(p[...,1]-.46)-.14))
def parts(kind): # robe, skin of the breast, head, hands: each a volume of its own
    op=lambda x,y:np.abs(x)-(.020+.50*np.clip(y-.335,0,1)) # the robe is open in front in a long V
    def robe(p):
        x,y,z=p[...,0],p[...,1],p[...,2]
        if kind=='kin':b=king(p)[0];b=b-.0060*np.sin(x*70+.6*np.sin(y*14))*np.clip((.10-y)/.1,0,1)-.004*np.sin(np.hypot(x,y-.58)*80)*np.clip((.44-y)/.08,0,1)*np.clip((y-.12)/.06,0,1);return np.maximum(b,y-.585)
        t=seat(p)-.012;s,_=arms(p,kind);d=su(t,s,.016);h=np.hypot(x*1.05,y-.62)
        d=d-.0060*np.sin(h*78+1.2*np.sin(x*9))*np.clip((z+.06)/.08,0,1)*np.clip((.47-y)/.08,0,1)*np.clip((y-.19)/.05,0,1)-.0085*np.sin(np.arctan2(y-.02,x*.9)*9+np.hypot(x,z-.1)*34)*np.clip((.17-y)/.05,0,1)-.0050*np.sin(x*95)*np.clip((.34-np.abs(x))/.1,0,1)*np.clip((.05-y)/.02,0,1)
        V=op(x,y);f=(z>-.02)&(y>.33);d=d-np.where(f,.0075*np.exp(-((V-.012)/.010)**2),0);c=np.where(f,-V,-9.);return np.maximum(np.maximum(d,c),y-.575-.10*np.clip(-z,0,.1)*2)
    def skin(p):
        x,y,z=p[...,0],p[...,1],p[...,2];t=trunk(p);b=.010*np.exp(-((y-.352-.014*np.cos(x*42))/.014)**2)*(z>.04)*(np.abs(x)<.09) # upper hem of the under-robe, with its row of folds
        return np.maximum(np.maximum(t-b,.30-y),np.maximum(-z-.02,y-.56))
    o={'robe':(robe,.0052,9500),'head':(lambda p:head(p,kind),.0034,9000),'hand':(lambda p:(king(p) if kind=='kin' else arms(p,kind))[1],.0034,4200)}
    if kind!='kin':o['skin']=(skin,.005,1100)
    return o
BOX=dict(robe=((-.47,-.03,-.27),(.47,.64,.41)),head=((-.17,.44,-.19),(.17,.97,.22)),hand=((-.34,.04,.10),(.34,.63,.36)),skin=((-.2,.28,-.03),(.2,.58,.19)))
def make(kind):
    P,N,T,K=[],[],[],[];k0=0
    for nm,(f,step,tris) in parts(kind).items():
        lo,hi=[np.array(v,float) for v in BOX[nm]];lo[1]=-.36 if kind=='kin' and nm=='robe' else lo[1];n=np.ceil((hi-lo)/step).astype(int);X=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*step for i in range(3)],indexing='ij'),-1);D=f(X).astype(np.float32);D[[0,-1]]=D[:,[0,-1]]=D[:,:,[0,-1]]=np.maximum(D[[0,-1]].max(),.01)
        v,t,_,_=marching_cubes(D,0.,spacing=(step,)*3);q,t=fs.simplify((v+lo).astype(np.float32),t.astype(np.uint32),target_count=tris,agg=2);q=q.astype(float);e=.0022;g=np.stack([f(q+np.eye(3)[i]*e)-f(q-np.eye(3)[i]*e) for i in range(3)],-1);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9;c=np.cross(q[t[:,1]]-q[t[:,0]],q[t[:,2]]-q[t[:,0]])
        if (c*g[t].sum(1)).sum(1).mean()<0:t=t[:,::-1]
        k=np.full(len(q),dict(robe=0,skin=1,head=1,hand=1)[nm])
        if nm=='head':
            h=inhead(q);x,y,z=h.T;Y=.775;m=y>Y+.055-.30*np.maximum(0,.02-z)-2.7*np.abs(x)**2-.25*np.maximum(0,.055-z);ear=(np.abs(x)>.088)&(np.abs(z+.006)<.020)&(y<Y+.045)
            if kind in('ami','sak','bos','gwa'):k[m&~ear]=2;k[(y>Y+.133)&(np.hypot(x,z+.012)<.017)]=5;k[(np.hypot(x,y-Y-.100)<.014)&(z>.04)]=5;k[(np.abs(x)>.108)&(y<Y-.03)]=2
            elif kind=='jij':k[(y>Y+.046-.9*np.maximum(0,.05-z))&~ear]=2
        P.append(q);N.append(g);T.append(t+k0);K.append(k);k0+=len(q)
    # lines of the face, laid on the surface from the front: brows, lids, lips, moustache
    F=lambda x,y:max((z for z in np.linspace(.13,.03,201) if face(np.array([x,y,z]),kind)<0),default=.05);L=[];Y=.775
    for s in(1,-1):
        for pts,w,c in(([(.012,Y+.026),(.026,Y+.034),(.042,Y+.034),(.058,Y+.026)],.0019,4),([(.015,Y-.0015),(.026,Y+.0005),(.040,Y+.0015),(.055,Y+.0045)],.0021,4),([(.004,Y-.0385),(.014,Y-.0415),(.021,Y-.039)],.0011,6)):
            q=np.array(pts);t=np.linspace(0,1,9);u=np.linspace(0,1,len(q));x=np.interp(t,u,q[:,0]);y=np.interp(t,u,q[:,1]);y[1:-1]=(y[:-2]+2*y[1:-1]+y[2:])/4;L.append((np.array([[s*a,b,F(a,b)+.0004] for a,b in zip(x,y)]),w,c))
    for y0,b,w in((Y-.0475,.0016,.0042),(Y-.0570,-.0012,.0046)):x=np.linspace(-.019,.019,9);L.append((np.array([[a,y0+b*np.cos(a*160)*.9+abs(a)*.10,F(a,y0)+.0008] for a in x]),w,3))
    q,g,t,k=np.concatenate(P),np.concatenate(N),np.concatenate(T),np.concatenate(K);print(kind,len(q),len(t),q.min(0).round(3),q.max(0).round(3))
    return q.astype(np.float32),g.astype(np.float32),t.astype(np.uint16),k.astype(np.uint8),np.array([[*outhead(a),w*HS,c,i] for i,(A,w,c) in enumerate(L) for a in A],np.float32).reshape(-1,6)
if __name__=='__main__':
    f_=ROOT+'/blend/bud.npz';O=dict(np.load(f_)) if _o.path.exists(f_) else {}
    for k in sys.argv[1:] or['ami','sak','bos','jij','gwa','kin']:
        for s,a in zip('pntkl',make(k)):O[k+'_'+s]=a
    np.savez_compressed(f_,**O)
