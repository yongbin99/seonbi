"""Pictures for Unreal that are drawn or put together here: loose grain (a54 long, a55 round), the coarse weave of straw sacks (a56). python3 unreal/pictures.py; with a folder of Poly Haven pictures as argument: the three kinds of ground (a150-a152)"""
import os,sys,numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));TX=HERE+'/Hanyang/Source/tex/';os.makedirs(TX,exist_ok=True)
def relief(h,k): # normal picture from heights in pixels, green pointing down as Unreal expects
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.stack([-dx,-dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return ((n*.5+.5)*255).round().astype(np.uint8)
def grain(num,a,b,count,seed,N=1024): # ellipsoids of half length a and half width b, laid on each other like poured grain
    r=np.random.default_rng(seed);H=np.zeros((N,N));C=np.zeros((N,N));q=int(a)+2;Y,X=np.mgrid[-q:q+1,-q:q+1]
    for i in range(count):
        t=r.uniform(0,np.pi);c,s=np.cos(t),np.sin(t);u=(X*c+Y*s)/a;v=(-X*s+Y*c)/b;k=1-u*u-v*v;m=k>0;x,y=r.integers(0,N,2);iy=(y+Y)%N;ix=(x+X)%N;base=H[iy,ix][m].mean()*.75+b*.1;h=base+b*1.1*np.sqrt(np.maximum(k,0))+u*r.normal(0,.25)*b;z=m&(h>H[iy,ix]);H[iy[z],ix[z]]=h[z];C[iy[z],ix[z]]=r.normal(0,1)+.0*u[z]-.55*(np.abs(u[z])>.82)
    from scipy.ndimage import gaussian_filter as g
    lo=g(H,b*1.1,mode='wrap');ao=np.clip(1+(H-lo)/(b*1.6),.28,1.12);c=np.clip(.80*ao*(1+.075*C),0,1)[...,None]*np.array([1.,.985,.955]);Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(TX+f'a{num}.jpg',quality=94,subsampling=0);Image.fromarray(relief(H,.55)).save(TX+f'n{num}.jpg',quality=94,subsampling=0);Image.fromarray(np.stack([np.full((N,N),150,np.uint8),np.full((N,N),255,np.uint8),(ao.clip(0,1)*255).astype(np.uint8)],-1)).save(TX+f'm{num}.png')
def weave(num,N=1024,rows=52,cords=8,seed=4): # coarse straw weave of a sack: bunches of stalks over and under twisted cords, with stray ends. 0.6 m wide
    r=np.random.default_rng(seed);y,x=np.mgrid[:N,:N].astype(float);T=2*np.pi/N;H=np.zeros((N,N));C=np.zeros((N,N,3));h0=N/rows
    w=y+2.6*np.sin(x*T*2+1)*np.sin(y*T*3)+1.6*np.sin(x*T*5+y*T*2);row=np.floor(w/h0).astype(int);t=(w/h0-row)*2-1;row%=rows;px=np.pi*cords*x/N;par=np.where(row%2,1,-1);over=.5+.5*np.sin(px*1.0+0.)*0+.5*par*np.cos(px)*1.0 # weft over (1) or under (0) each cord
    pal=np.array([[.80,.68,.42],[.70,.57,.33],[.62,.50,.30],[.86,.76,.52],[.52,.43,.27],[.74,.66,.44]]);n=4;ph=r.uniform(0,6.28,(rows,n));lv=r.integers(0,6,(rows,n));lb=r.uniform(.8,1.12,(rows,n));rh=r.uniform(.75,1.1,rows)
    for k in range(n): # stalks of a bunch cross each other
        c=-.72+k*.48+.30*np.sin(x*T*(3+k)+ph[row,k]);d=(t-c)/.40;a=1-d*d;m=a>0;h=(rh[row]*(.55+.45*over))*h0*.42*np.sqrt(np.maximum(a,0))+.9*np.sin(ph[row,k]+x*T*(2+k))+h0*.25*over;z=m&(h>H);H=np.where(z,h,H);q=pal[lv[row,k]]*(lb[row,k]*(.93+.07*np.sin(x*T*17+ph[row,k]*3)))[...,None];C=np.where(z[...,None],q,C)
    cx=(px/np.pi+.5)%1-.5;b=1-(cx*N/cords/(h0*.42))**2;hc=h0*(.34+.10*np.sin(y*T*rows*1.5+cx*30))*np.sqrt(np.maximum(b,0))+h0*.12;z=(b>0)&(hc>H*(.62+.6*over));H=np.where(z,hc,H);C=np.where(z[...,None],np.array([.60,.47,.28])*(.9+.15*np.sin(y*T*rows*1.5+cx*30))[...,None],C)
    for _ in range(420): # stray stalks lying across
        a=r.normal(0,.35)+(np.pi/2 if r.random()<.15 else 0);L=r.uniform(30,120);s=np.arange(0,L,.5);X=(r.uniform(0,N)+np.cos(a)*s+4*np.sin(s/40));Y=r.uniform(0,N)+np.sin(a)*s+5*np.sin(s/33+a);c=pal[r.integers(6)]*r.uniform(.9,1.2)
        for o,hh in((-1,.7),(0,1.),(1,.7)):i=(Y+o).astype(int)%N;j=X.astype(int)%N;H[i,j]=h0*.95*hh+1.5;C[i,j]=c*(.75+.25*hh)
    from scipy.ndimage import gaussian_filter as g
    H=g(H,.7,mode='wrap');lo=g(H,h0*.5,mode='wrap');ao=np.clip(1+(H-lo)/(h0*.55),.30,1.12);C=np.clip(C*ao[...,None],0,1);C=C*(.94+.10*g(r.normal(0,1,(N,N)),28,mode='wrap')*28)[...,None].clip(.8,1.1)
    Image.fromarray((np.clip(C,0,1)*255).astype(np.uint8)).save(TX+f'a{num}.jpg',quality=93,subsampling=0);Image.fromarray(relief(H,.40)).save(TX+f'n{num}.jpg',quality=93,subsampling=0);Image.fromarray(np.stack([np.full((N,N),225,np.uint8),np.full((N,N),255,np.uint8),(ao.clip(0,1)*255).astype(np.uint8)],-1)).save(TX+f'm{num}.png')
def oldcloth(num,N=2048,strips=7,seed=11): # awning sewn of narrow lengths of hemp cloth, 2.4 m wide: rain marks, soot, mildew, patches
    from scipy.ndimage import gaussian_filter as g,gaussian_filter1d as g1
    r=np.random.default_rng(seed);no=lambda s,k=1:(lambda a:a/a.std())(g(r.normal(0,1,(N//k,N//k)),s/k,mode='wrap')).repeat(k,0).repeat(k,1)
    y,x=np.mgrid[:N,:N].astype(float);thr=g1(r.normal(0,1,(N,N)),7,1,mode='wrap')+g1(r.normal(0,1,(N,N)),7,0,mode='wrap');thr/=thr.std();L=np.ones((N,N));w=N/strips;s=x/w+.012*np.sin(y/N*6.283*2);i=np.floor(s).astype(int)%strips;f=s-np.floor(s);L*=(1+r.normal(0,.05,strips))[i];e=np.minimum(f,1-f)*w;seam=np.exp(-(e/2.2)**2);L*=1-.40*seam;pk=np.exp(-((e-9)/5)**2)*np.sin(y*.21+i*2);H=thr*.35+2.5*np.exp(-((e-7)/6)**2)-3*seam+pk*1.2
    n=no(120,8);m=no(38,4);a=n+.35*m;st=1/(1+np.exp(-(a-.35)*9));edge=np.exp(-((a-.35)/.07)**2);n2=no(70,4)+.4*no(16,2);st2=1/(1+np.exp(-(n2-.9)*8));ed2=np.exp(-((n2-.9)/.08)**2);sk=g1(g1(r.normal(0,1,(N,N)),240,0,mode='wrap'),5,1,mode='wrap');sk=np.clip(sk/sk.std()-.4,0,2.5);mil=np.clip(no(5,1)*.6+no(60,4)*.8-2.0,0,1)
    D=.10*st+.075*edge+.08*st2+.09*ed2+.075*sk+.36*mil+.05*np.abs(m)+.05*np.clip(n+1,0,3);C=np.clip(L*(1-D)*(1+.055*thr),.12,1)[...,None]*.90;dirt=np.clip(D*1.7,0,1)[...,None];C=C*(1-dirt*np.array([.0,.10,.24]))
    for _ in range(7): # patches, each darned on with a running stitch
        px,py=r.integers(0,N,2);pw,ph=r.integers(90,230,2);j=(px+np.arange(pw))%N;q=(py+np.arange(ph))%N;K=np.ix_(q,j);X,Y=np.meshgrid(np.arange(pw),np.arange(ph));d=np.minimum(np.minimum(X,pw-1-X),np.minimum(Y,ph-1-Y));C[K]=(C[K]*.35+.45*np.array([[.92,.90,.86],[.62,.68,.74],[.80,.70,.55],[.72,.70,.66]][r.integers(4)])*(1+.06*thr[K][...,None]))*(1-.4*(d<2))[...,None]*(1-.30*((np.abs(d-9)<1.6)&(((X+Y)%17)<9)))[...,None];H[K]+=2.5*np.clip(d/3,0,1)
    cr=no(26,2)*2.2+no(90,8)*5;Image.fromarray((np.clip(C,0,1)*255).astype(np.uint8)).save(TX+f'a{num}.jpg',quality=92,subsampling=0);Image.fromarray(relief(H*.8+cr,.42)).save(TX+f'n{num}.jpg',quality=92,subsampling=0);Image.fromarray(np.stack([np.full((N,N),238,np.uint8),np.full((N,N),255,np.uint8),np.full((N,N),255,np.uint8)],-1)).resize((512,512)).save(TX+f'm{num}.png')
def fur(num,N=1024,seed=5): # short coat of an ox, hairs lying lengthwise. 0.6 m wide
    from scipy.ndimage import gaussian_filter as g,gaussian_filter1d as g1,map_coordinates as mc
    r=np.random.default_rng(seed);h=np.zeros((N,N))
    for s,l,k in((.55,6,1.),(.9,9,.6)):a=g1(g1(r.normal(0,1,(N,N)),l,1,mode='wrap'),s,0,mode='wrap');h+=k*a/a.std()
    y,x=np.mgrid[:N,:N].astype(float);T=6.28318/N;h=mc(h,[(y+6*np.sin(x*T*2+np.sin(y*T*2))+1.5*np.sin(x*T*5+y*T*3))%N,(x+8*np.sin(y*T*5))%N],order=1,mode='wrap');h/=h.std();b=g(r.normal(0,1,(N,N)),45,mode='wrap');b/=b.std();C=np.clip(.76+.045*h+.040*b,.2,1)[...,None]*np.array([1.,.97,.92]);Image.fromarray((C*255).clip(0,255).astype(np.uint8)).save(TX+f'a{num}.jpg',quality=93,subsampling=0);Image.fromarray(relief(h*.9+b*2,.35)).save(TX+f'n{num}.jpg',quality=93,subsampling=0);Image.fromarray(np.stack([(185-12*h).clip(130,235).astype(np.uint8),np.full((N,N),255,np.uint8),np.full((N,N),255,np.uint8)],-1)).save(TX+f'm{num}.png')
def skin(num,N=512,seed=6): # pores and fine lines, laid many times over a face; and relief of the features from each skin sheet
    from scipy.ndimage import gaussian_filter as g
    r=np.random.default_rng(seed);h=np.zeros((N,N));p=r.integers(0,N,(2600,2));h[p[:,0],p[:,1]]=-1;h=g(h,1.6,mode='wrap')*14;c=g(r.normal(0,1,(N,N)),3.2,mode='wrap');c/=c.std();h+=-.35*np.exp(-(c/.16)**2);h=g(h,.7,mode='wrap');Image.fromarray(relief(h,1.1)).save(TX+f'n{num}.jpg',quality=94,subsampling=0)
    for k in range(121,129):q=np.array(Image.open(TX+f'a{k}.png').convert('L')).astype(float);b=g(q,1.0)-g(q,7.);Image.fromarray(relief(np.clip(b,-26,26),.045)).save(TX+f'n{k}.jpg',quality=94,subsampling=0)
def ground(num,src,name,px=2048,tone=(1,1,1),gam=1.): # colour with the height of the surface in alpha, relief beside it
    q=np.array(Image.open(f'{src}/{name}_Diffuse.jpg').convert('RGB').resize((px,px),Image.LANCZOS)).astype(float)/255;f=next(src+'/'+name+'_Displacement'+e for e in('.jpg','.png') if os.path.exists(src+'/'+name+'_Displacement'+e));h=np.array(Image.open(f)).astype(float);h=h if h.ndim==2 else h[...,0];lo,hi=np.percentile(h,[.5,99.5]);h=np.clip((h-lo)/(hi-lo),0,1);h=np.array(Image.fromarray((h*255).astype(np.uint8)).resize((px,px),Image.LANCZOS))
    q=np.clip(q**gam*np.array(tone),0,1);Image.fromarray(np.dstack([(q*255).astype(np.uint8),h])).save(TX+f'a{num}.png');Image.open(f'{src}/{name}_nor_dx.jpg').convert('RGB').resize((px,px),Image.LANCZOS).save(TX+f'n{num}.jpg',quality=94,subsampling=0)
# trodden earth, churned mud, loose crumbs (Poly Haven, CC0), toned towards the pale brown of Seoul's weathered granite
GD=((150,'dry_mud_field_001',(1.42,1.26,1.05)),(151,'brown_mud_03',(1.18,1.02,.82)),(152,'brown_mud_dry',(1.05,1.08,1.12)))
def wide(src): # what grows and what is bare beyond the streets: undergrowth (154), granite (155), and rows of a dry field (156, 2.8 m wide, four ridges)
    P=2048
    def get(name):
        q=np.array(Image.open(f'{src}/{name}_diff_2k.jpg').convert('RGB').resize((P,P),Image.LANCZOS)).astype(float)/255;h=np.array(Image.open(f'{src}/{name}_disp_2k.jpg').convert('L').resize((P,P),Image.LANCZOS)).astype(float);lo,hi=np.percentile(h,[.5,99.5]);n=np.array(Image.open(f'{src}/{name}_nor_gl_2k.jpg').convert('RGB').resize((P,P),Image.LANCZOS));n[...,1]=255-n[...,1];return q,np.clip((h-lo)/(hi-lo),0,1),n
    def out(num,q,h,n):Image.fromarray(np.dstack([(np.clip(q,0,1)*255).astype(np.uint8),(h*255).astype(np.uint8)])).save(TX+f'a{num}.png');Image.fromarray(n).save(TX+f'n{num}.jpg',quality=93,subsampling=0)
    from scipy.ndimage import gaussian_filter as g
    q,h,n=get('leafy_grass');out(154,q*np.array([.79,.91,.64]),h,n);q2,h2,n2=get('aerial_rocks_02');out(155,np.clip(q2*np.array([1.14,1.10,1.04]),0,1),h2,n2)
    gaussian=lambda h:g(h,1.2,mode='wrap')
    b=np.array(Image.open(TX+'a152.png')).astype(float)/255;bn=np.array(Image.open(TX+'n152.jpg')).astype(float);r=np.random.default_rng(156);y,x=np.mgrid[:P,:P]/P;w=g(r.normal(0,1,(P,P)),60,mode='wrap');w/=w.std();t=(y*4+.05*w)%1;ridge=.5-.5*np.cos(t*6.28318);cl=g(r.normal(0,1,(P,P)),22,mode='wrap');cl/=cl.std();plant=np.clip((np.exp(-((t-.5)/.17)**2)*(1.05+.45*cl)+.35*(h-.5)-.42)*5,0,1)
    col=b[...,:3]*(.84+.48*ridge)[...,None]*np.array([1.0,.95,.88]);gq=q[:, ::-1]*np.array([.74,1.02,.58])*(.7+.5*h[:, ::-1])[...,None];col=col*(1-plant[...,None])+gq*plant[...,None];H=ridge*.55+.25*b[...,3]*(1-plant)+plant*(.2+.25*h[:, ::-1]);out(156,col,np.clip(H,0,1),relief(gaussian(H)*60,.22))
if __name__=='__main__':
  if len(sys.argv)>2:wide(sys.argv[2]);sys.exit()
  if len(sys.argv)>1:[ground(n,sys.argv[1],k,tone=t) for n,k,t in GD]
  else:grain(54,15,6.2,22000,1);grain(55,15,14,9000,2);weave(56);oldcloth(58);fur(57);skin(59)
