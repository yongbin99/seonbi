"""People, animals, trees and weeds as standing models for Unreal: python3 unreal/life.py [skins] [trees] [weeds] -> $HANYANG_WORK/b/<name>.pkl as plain arrays, pictures to Source/tex
People, ox and pony get their movement in motion.py, which calls this file for colours and dirt. Layers above 100: 100 leaves, 101-104 bark, 110 hair, 111 horsehair gauze, 112 and 113 the two dyed cloths, 121-129 skin sheets."""
import os,sys,json,pickle,struct,numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT+'/blend');W=os.environ.get('HANYANG_WORK',ROOT+'/work');B=W+'/b/';TX=HERE+'/Hanyang/Source/tex/'
# name: (figure, how worn and dusty the clothes are)
FOLK=dict(yang0=('yangban',.28),por0=('porter',.9),wom0=('woman',.45),sit0=('merchant',.5),buy0=('buyer',.6),eld0=('elder',.4),ser0=('servant',.8),ven0=('vendor',.85),lad0=('lady',.2),boy0=('boy',.8),stu0=('student',.3),gua0=('guard',.4),off0=('official',.12),ofw0=('officialw',.12),stw0=('studentw',.3),
 por1=('porter2',.85),por2=('carrier',1.),por3=('potter',.95),yang1=('gent',.18),yang2=('townsman',.5),wom1=('oldwife',.55),wom2=('watergirl',.7),boy1=('girl',.55),ser1=('hand',.8),ser2=('cook',.9),ven1=('seller',.65),ven2=('granny',.7),buy1=('uncle',.3),buy2=('farmer',.95),sit1=('oldseller',.6),lad1=('dame',.2),
 por4=('baler',.95),por5=('brusher',1.),wom3=('bundler',.45),wom4=('greener',.75),squ1=('squatter',.85),squ2=('squatwife',.7),eat1=('eater',.75),eat2=('eater2',.85),mom1=('mother',.45),
 bea0=('bearer',.8),bea1=('bearer2',.9),run0=('runner',.45),lea0=('leafman',.6),spe0=('spearman',.45),cle0=('clerk',.25),cle1=('clerk2',.3),gro0=('groom',.95),ple0=('pleader',.9),bow0=('bower',.7),war0=('warder',.45),scr0=('scribe',.25), # the street of the ministries
 mon0=('monk',.3),moh0=('monkh',.5),mop0=('monkp',.2),mor0=('monkr',.2),abb0=('abbot',.15),mow0=('woodmonk',.9),nov0=('novice',.5),nun0=('nun',.3),nup0=('nunp',.2),nuw0=('nunw',.45),nus0=('nuns',.2)) # the temples outside the walls
RIDE=dict(rid0=('rider',.2),rid1=('rider2',.15),min0=('minister',.1),cou0=('councillor',.1)) # these sit on something that moves: motion.py
HEADCLOTH=dict(ven0=(.62,.54,.41),was0=(.55,.50,.42),ven2=(.50,.44,.34),squ2=(.60,.55,.44)) # colour of the cloth wound round the head
def save(name,p,n,u,c,t):pickle.dump(tuple(np.asarray(a) for a in(p,n,u,c,t)),open(B+name+'.pkl','wb'));print(f'{name:9s} {len(t):7d} triangles',p.min(0).round(2),p.max(0).round(2),[int(x) for x in np.unique(np.floor(c[:,3]))],flush=True)
def normals(p,t): # smooth over seams: points at one place share their normal
    f=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);_,k=np.unique(np.round(p*2e4).astype(np.int64),axis=0,return_inverse=True);k=k.ravel();s=np.zeros((k.max()+1,3))
    for i in range(3):np.add.at(s,k[t[:,i]],f)
    n=s[k];n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12);n[np.linalg.norm(n,axis=1)<.5]=[0,1,0];return n # surfaces back to back cancel out: point up
def live(q,seed): # skin sheet: brows, lids and folds stand out more, colour mottled by blood, sun and freckles
    from scipy.ndimage import gaussian_filter as g
    a=np.asarray(q).astype(float);r=np.random.default_rng(seed);s=a.shape[0]/1024;b=np.stack([g(a[...,i],9*s) for i in range(3)],-1);w=np.stack([g(a[...,i],34*s) for i in range(3)],-1);no=lambda k:(lambda v:v/v.std())(g(r.normal(0,1,a.shape[:2]),k*s))
    o=w+(b-w)*1.35+(a-b)*1.75;m=no(2.2)*.016+no(7)*.018+no(26)*.022;red=no(11)*.020;f=np.clip(no(1.3)-2.3,0,1)*.22;o*=(1+m-f)[...,None]*(1+red[...,None]*np.array([.4,-1.,-1.1]));return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
def dress(name,d,Q): # colours, dirt and layers of a figure; Q: its moments (motion.py). Returns the points at rest, the rest of the model and the folds added to a head cloth
        m=Q.mean(0);p=Q[int(((Q-m)**2).sum((1,2)).argmin())].copy();p0=p.copy();w=(FOLK.get(name) or RIDE[name])[1];t=d['t'].astype(np.int64);u=d['uv'].astype(float).copy();c=d['c'].astype(float).copy();l=np.floor(c[:,3]).astype(int);n=normals(p,t)
        cl=(l==44)|(l==45);g=(c[:,:3]@[.3,.6,.1])[:,None];c[:,:3]=np.where(cl[:,None],g+(c[:,:3]-g)*.8,c[:,:3])
        h=p[:,1]-p[:,1].min();s=np.clip(h/.42,0,1);s=s*s*(3-2*s);m=(1-s)*(.55+.45*(.5+.5*np.sin(p[:,0]*23+p[:,2]*17+h*9)));c[:,:3]*=np.where(cl[:,None],1-m[:,None]*np.array([.42,.52,.63]),1) # mud on the hems
        x,y,z=p.T;j=sum(map(ord,name));r=.5*np.sin(x*9+j)*np.sin(y*7+z*5+j)+.35*np.sin(x*23+z*19+j*2)*np.sin(y*21+j)+.25*np.sin(y*61+x*37)*np.sin(z*53+x*29+j);d=np.clip(r*1.5-.08,0,1)
        seat=np.exp(-((y-y.min()-.80)/.16)**2)*(n[:,2]<-.2)*.5+np.exp(-((y-y.min()-1.38)/.10)**2)*.35;m=np.clip(d*w*1.05+w*seat*(.8+.6*r)+.10*w,0,.85);c[:,:3]*=np.where(cl[:,None],1-m[:,None]*np.array([.38,.48,.62]),1) # dust and sweat: working people's clothes more than scholars'
        f=(l==70)
        if f.any():u[f]=np.c_[.00073+(.14575-.00073)*u[f,0],1.30068+(1.58735-1.30068)*u[f,1]]*[1,.5];u[f,1]/=.344186
        
        if name in HEADCLOTH: # a cloth wound round the head: folds, undyed and worn
            f=(l==12)&(p[:,1]>p[l==65 if (l==65).any() else l>60,1].max()-.13);a=np.arctan2(p[f,0]-p[f,0].mean(),p[f,2]-p[f,2].mean());hh=p[f,1]*150+2.2*np.sin(a*2+.6)+1.1*np.sin(a*5);p[f]+=n[f]*(.0045*np.sin(hh)+.003*np.sin(a*9+p[f,1]*60))[:,None];n=np.where(f[:,None],normals(p,t),n);c[f,:3]=np.array(HEADCLOTH[name])*(.82+.18*np.sin(hh))[:,None]
        for z,q in((50,(1.5,26.25)),(51,(56.25,26.25))):u[l==z]*=q # threads of the horsehair
        c[:,3]=np.select([l>=200,l==44,l==45,l==60,l==50,l==51,l==70,l>60],[l,312,313,310,311,311,42,l+260],l);return p0,u,c,t,(p-p0 if np.abs(p-p0).max()>0 else None)
def skins():
    N=['misc.png','ym.jpg','mm.jpg','om.jpg','yf.jpg','mf.jpg','of.jpg','bm.jpg','bf.jpg'];T=ROOT+'/jongno/tex/p/'
    for i,f in enumerate(N):q=Image.open(T+f);q=q if i==0 else live(q.convert('RGB'),i);q.save(TX+f'a{110 if i==0 else 120+i}.png')
    n=512;y,x=np.mgrid[:n,:n]/n;a=np.abs(np.modf(x*16)[0]-.5)*2;b=np.abs(np.modf(y*16)[0]-.5)*2;e=lambda v:np.clip((v-.45)/.25,0,1);k=np.maximum(e(a),e(b));o=np.zeros((n,n,4),np.uint8);o[...,:3]=235;o[...,3]=(k*255);Image.fromarray(o).save(TX+'a111.png')
def coats(): # ox and pony with coat, nostrils and mouth, and the bones that carry each point
    O={}
    for k,(P,J) in pickle.load(open(W+'/beasts.pkl','rb')).items():
        p=[];n=[];u=[];c=[];t=[];w_=[];o=0
        for q in P:
            w_.append(q['W'])
            v=q['v'];l=8 if q['mat']=='hide' else 12;p.append(v);n.append(q['n']);u.append(np.c_[v[:,2]+.6*np.abs(v[:,0]),v[:,1]+.75*np.abs(v[:,0])]/.6 if l==8 else v[:,[2,1]]*1.6)
            h=q['c']**1.9*1.2;g=(h@[.3,.6,.1])[:,None]
            if l==8:h=(g+(h-g)*.62)*np.array([1.02,.86,.68])*(.86+.10*np.sin(v[:,2]*7+3*np.sin(v[:,1]*9))*np.sin(v[:,1]*11+v[:,0]*8)+.05*np.sin(v[:,2]*41+v[:,1]*13))[:,None];w=np.clip(1-v[:,1]/.55,0,1)[:,None]**1.3*.75;h=h*(1-w)+np.array([.30,.25,.19])*w # coat with darker patches, mud on the legs
            if l==8: # the real coat: hair, dark along the back and on the shins, pale round the muzzle, eyes and belly, caked mud behind
                x,y,z=v.T;f=np.clip((y-1.12)/.3,0,1)*(z<.9);a=np.sin(z*5+x*7)*np.sin(y*6+z*3)+.5*np.sin(z*13+y*9)*np.sin(x*17+y*5);h=h*1.45*np.array([.86,1.02,1.12])*(1-.38*f+.12*a)[:,None];b=np.clip((.78-y)/.16,0,1)*np.clip((y-.5)/.1,0,1)*(np.abs(z)<.6);h=h*(1+.28*b)[:,None];e=z.max();s=np.clip((z-(e-.20))/.16,0,1)[:,None]**1.4;h=h*(1-s)+(h*.30+(np.array([.27,.21,.165]) if k=='ox' else np.array([.10,.085,.08]))*.70)*s;cake=(np.clip((-z-.45)/.35,0,1)*np.clip((1.05-y)/.5,0,1)*np.clip(.5+.8*np.sin(z*21+y*15)*np.sin(y*27+x*19),0,1)*.7)[:,None];h=h*(1-cake)+np.array([.19,.155,.115])*cake;l=257
            c.append(np.c_[h,np.full(len(v),l)]);t.append(q['t']+o);o+=len(v)
        v=np.concatenate(p);e=v[:,2].max();w=v[v[:,2]>e-.10];yc=(w[:,1].min()+w[:,1].max())/2;hx=w[:,0].max()
        def bead(q,s,col): # small dark ellipsoid
            nonlocal o
            a,b=np.meshgrid(np.linspace(0,2*np.pi,13),np.linspace(0,np.pi,8),indexing='ij');N=np.stack([np.cos(a)*np.sin(b),np.cos(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3);i=(np.arange(12)[:,None]*8+np.arange(7)).ravel();p.append(N*s+q);n.append(N);u.append(N[:,:2]);c.append(np.tile([*col,3.],(len(N),1)));t.append(np.r_[np.c_[i,i+8,i+1],np.c_[i+1,i+8,i+9]]+o);o+=len(N)
        def skinat(x,y):j=np.argmin(np.hypot(v[:,0]-x,v[:,1]-y)-1e3*(v[:,2]>e-.22));return v[j]
        for sx in(1,-1):bead(skinat(sx*hx*.45,yc+.022)-[0,0,.004],(.012,.007,.008),(.03,.022,.02)) # nostrils
        m=[skinat(x,yc-.035-abs(x)*.25) for x in np.linspace(-hx*.8,hx*.8,9)];[bead(q-[0,0,.003],(.011,.003,.005),(.04,.028,.024)) for q in m] # line of the mouth
        w_=np.concatenate(w_);e=np.zeros((o-len(w_),w_.shape[1]));e[:,4]=1;O[k]=(*map(np.concatenate,(p,n,u,c,t)),np.r_[w_,e],J,0)
    return O
TK=['pine0','pine1','zelk','oak','willow','ginkgo','fruit','jujube','juniper','shrub','azalea','hedge','grass','sward','reed','holly','veg','pepper','gourd','lotus']
def trees(src):
    b=open(src,'rb').read();n,=struct.unpack('<I',b[:4]);h=json.loads(b[4:4+n]);o=4+n;g=lambda a,dt,m,k:np.frombuffer(b,dt,m*k,o+a).reshape(m,k)
    for k in TK:
        e=h[k]['l'][0];m=e['nv'];p=g(e['p'],'<i2',m,4)[:,:3]/1500;nn=g(e['n'],'i1',m,4)[:,:3]/127;u=g(e['u'],'<i2',m,2)/2048;a=g(e['c'],'u1',m,4).astype(float);t=np.frombuffer(b,'<u2',e['ni'],o+e['i']).reshape(-1,3).astype(np.int64);l=a[:,3].round().astype(int);leaf=l<20;c=np.ones((m,4))
        q=(a[:,1]/255)[:,None]*.6+.2;c[:,:3]=np.where(leaf[:,None],(np.array([.80,.90,.72])*(1-q)+np.array([1.14,1.08,.86])*q)*(.42+.58*a[:,:1]/255),a[:,:1]/255);nn=nn+np.where(leaf[:,None],[0,.35,0],0);u=np.asarray(u,float).copy()
        cell=l[leaf];f=np.modf(u[leaf]*4)[0];ok=np.abs(np.floor(u[leaf]*4+1e-6)-np.c_[cell%4,cell//4]).max(1)<1.01;print(k,'atlas cells agree %.3f'%ok.mean() if leaf.any() else k)
        c[:,3]=np.where(leaf,300,301+np.clip(l-20,0,3));save('T_'+k,p,nn,u,c,t)
    q=Image.open(ROOT+'/jongno/tex/leaf.webp').convert('RGBA');q.save(TX+'a100.png');k=Image.open(ROOT+'/jongno/tex/bark.jpg').convert('RGB');s=k.width//4
    for i in range(4):k.crop((i*s,0,i*s+s,s)).save(TX+f'a{101+i}.png');z=np.array(k.crop((i*s,s,i*s+s,2*s)));z[...,1]=255-z[...,1];Image.fromarray(z).save(TX+f'n{101+i}.jpg',quality=94,subsampling=0)
# clumps of weeds: (scan, parts, how many, spread, sizes); a strip lies along x for wall feet and drain sides
WD=dict(wd0=[('grass_medium_02',(0,1,2,3,4),16,(.9,.22),(.5,1.)),('weed_plant_02',(0,1,2),4,(.8,.2),(.7,1.1))],wd1=[('dandelion_01',(2,3,4),6,(.8,.2),(.8,1.2)),('grass_medium_01',(3,4,5,6,7),12,(.9,.2),(.8,1.3))],wd2=[('nettle_plant',(4,5,0,1),16,(.7,.25),(1.6,2.6)),('grass_medium_02',(0,2,4),7,(.9,.25),(.5,.9))],wd3=[('celandine_01',(0,1,4),7,(.8,.22),(.7,1.1)),('weed_plant_02',(0,1,2,3),8,(.9,.22),(.8,1.4))],wd4=[('shrub_03',(0,1,2,3),9,(.5,.3),(1.3,2.2)),('grass_medium_02',(1,2,3),8,(.7,.35),(.6,1.))],wd5=[('grass_medium_02',(0,1,2,3,4),34,(1.2,1.0),(.45,.9)),('dandelion_01',(2,3,4),6,(1.1,.9),(.7,1.1)),('weed_plant_02',(2,3,4),8,(1.1,.9),(.8,1.2))],wd6=[('fern_02',(0,3),3,(.4,.2),(.4,.6)),('grass_medium_01',(0,1,2),5,(.7,.25),(.9,1.3))])
def weeds():
    from lib import rotm
    for k,L in WD.items():
        r=np.random.default_rng(sum(map(ord,k[0]+k[2])));O=[[],[],[],[],[]];o=0
        for a,I,m,(sx,sz),(s0,s1) in L:
            S=pickle.load(open(f'{W}/scan/{a}.pkl','rb'))
            for j in range(m):
                p,n,u,c,t=S[I[j%len(I)]][1];s=r.uniform(s0,s1);M=rotm(r.uniform(0,6.28),r.normal(0,.12),r.normal(0,.12));c=c.copy();c[:,:3]*=np.array([1.05,1.0,.80])*r.uniform(.75,1.1);p=p-[0,p[:,1].min()+.012,0]
                for x,y in zip(O,((p*s)@M.T+[np.clip(r.normal(0,sx*.6),-sx,sx),0,np.clip(r.normal(0,sz*.6),-sz,sz)],n@M.T,u,c,t+o)):x.append(y)
                o+=len(p)
        save('M_'+k,*map(np.concatenate,O))
if __name__=='__main__':
    J=sys.argv[1:] or['skins','trees','weeds']
    if 'skins' in J:skins()
    if 'trees' in J:trees(os.environ.get('HANYANG_TREES',W+'/jongno_v3/data/trees.bin'))
    if 'weeds' in J:weeds()
