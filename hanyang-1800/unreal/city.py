"""Where everything in the whole city stands: python3 unreal/city.py -> unreal/city.npz (places) and $HANYANG_WORK/b/C_*.pkl (models made for it)
Takes the places handed over by the page (unreal/city.sh -> $HANYANG_WORK/cy), the ground of unreal/land.py and the market quarter of unreal/plan.py.
Lesser offices, shrines and palace halls that were never modelled one by one get the detailed building that comes nearest in size and kind, without its name board."""
import json,math,os,pickle,sys,collections,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import touch,land
from land import height,save,CY,B,D,X0,Z0,N
PI=math.pi;J=lambda k:json.load(open(CY+k+'.json'));RG=np.random.default_rng(1800);FA=json.load(open(HERE+'/fairs.json'));GONE={tuple(q) for q in FA['gone']};G=collections.defaultdict(list)
def put(folder,k,x,y,z,r=0.,ge=0.,gs=0.,sx=1.,sy=1.,sz=1.,extra=None):G[folder,k].append((x,y,z,r,ge,gs,sx,sy,sz)+tuple(extra or ()))
def loc(x,z,r,a,b):c,s=math.cos(r),math.sin(r);return x+a*c+b*s,z-a*s+b*c # a to the right, b to the front
BOX=(-370,730,-340,380);inside=lambda x,z,p=0:BOX[0]-p<x<BOX[1]+p and BOX[2]-p<z<BOX[3]+p
# ---- the sixteen rebuilt areas
def sites():
    same={}
    for k,n,g,h in J('hash'):same.setdefault(h,k) # models that several areas share are kept once
    name={k:same[h] for k,n,g,h in J('hash')};n=0
    for a,l in J('sites').items():
        for ks,x,y,z,r,t,pv,sl in l:
            if pv or (round(x,2),round(z,2)) in GONE:continue # its place is taken by the goods of fairs.py
            for k in ks:put('Sites',name[k],x,y,z,r,math.tan(t)*math.cos(r),-math.tan(t)*math.sin(r));n+=1
    print('sites',n,'models',len(set(name.values())))
# ---- houses
def sub(m,k):
    p,n,u,c,t=m;t=t[k];i,j=np.unique(t,return_inverse=True);return p[i],n[i],u[i],c[i],j.reshape(-1,3)
def flip(m):p,n,u,c,t=m;s=np.array([-1.,1,1]);return p*s,n*s,u,c,t[:,::-1]
def shear(m,a,b):
    p,n,u,c,t=m;p=p.copy();p[:,1]+=a*p[:,0]+b*p[:,2];n=n.copy();n[:,0]-=a*n[:,1];n[:,2]-=b*n[:,1];return p,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9),u,c,t
def houses():
    P=json.load(open(HERE+'/plan.json'))['things'];T=np.array([(o[1],o[3]) for o in P if 'd_' in o[0][:4]]);H=J('houses');L=np.array([(h[1],h[3]) for h in json.load(open(HERE+'/layout.json'))['houses']]);S=.1;M={};keep=[]
    for h in H:
        if inside(h[1],h[3]) and np.hypot(L[:,0]-h[1],L[:,1]-h[3]).min()>.6 and np.hypot(T[:,0]-h[1],T[:,1]-h[3]).min()<6:continue
        keep.append(h)
    for k in sorted({h[0] for h in keep}):
        m=touch.load('H_'+k+('_1' if k=='h6' else ''));l=m[3][:,3];y=((l>=64)&(l<128))[m[4][:,0]];M[k]=(sub(m,~y),sub(m,y) if y.any() else None)
    q=lambda h:(h[0],h[5],round(h[7]/S),round(h[8]/S));C=collections.Counter(q(h) for h in keep if M[h[0]][1]);have={k for k,v in C.items() if v>=8}|{(k,m,0,0) for k,m,_,_ in C};made=set();lean=[]
    for h in keep:
        k,x,y,z,r,m,p0,p1,p2,g=h[:10];b=f'C_{k}'+('x' if m<0 else '')
        if b not in made:made.add(b);save(b,flip(M[k][0]) if m<0 else M[k][0])
        put('Houses',b,x,y,z,r)
        if M[k][1]:
            w=q(h)
            if w not in have:w=min((v for v in have if v[:2]==w[:2]),key=lambda v:(v[2]*S-p1)**2+(v[3]*S-p2)**2)
            f='C_%sy%s_%d_%d'%(k,'x' if m<0 else '',w[2]+4,w[3]+4)
            if f not in made:made.add(f);v=flip(M[k][1]) if m<0 else M[k][1];save(f,shear(v,w[2]*S,w[3]*S))
            a,b_=p1-w[2]*S,p2-w[3]*S;lean.append(math.hypot(a,b_));c,s=math.cos(r),math.sin(r);put('Houses',f,x,p0,z,r,a*c+b_*s,-a*s+b_*c)
        if g and os.path.exists(B+'H_'+g+'.pkl'):put('Houses','H_'+g,x,y,z,r,sx=m)
    print('houses',len(keep),'of',len(H),'models',len(made),'yards lean at most',round(max(lean),3),'95%',round(float(np.percentile(lean,95)),3))
# ---- city wall: every length keeps upright joints, so its slope is built into the model
def wall():
    Q=.05;made={}
    def var(k,g):
        i=round(g/Q);f=f'C_{k}_{i+20}'
        if f not in made:m=touch.load('D_'+k);made[f]=1;save(f,shear(m,i*Q,0) if i else m)
        return f,i*Q
    for b,pp,h,_,st,A,E in J('wall'):
        x,z=(A[0]+E[0])/2,(A[1]+E[1])/2;L=math.hypot(E[0]-A[0],E[1]-A[1]);nx,nz=(A[2]+E[2])/2,(A[3]+E[3])/2;r=math.atan2(nx,nz);c,s=math.cos(r),math.sin(r);u=(E[0]-A[0])*c-(E[1]-A[1])*s # +x of the model runs from A to E or back
        g=(E[4]-A[4])/L*(1 if u>0 else -1);y=(A[4]+E[4])/2;f,g2=var(b,g);k=(L+.03)/5;ge,gs=0,0;put('City wall',f,x,y,z,r,0,0,k)
        if pp=='wph' or st and pp!='wph':
            if pp=='wph':
                for q in(-1,1):a,w=loc(x,z,r,q*L/4,0);put('City wall','D_wph',a,y+g*q*L/4,w,r,0,0,k)
            else:put('City wall','D_'+pp,x,y,z,r,0,0,k)
        else:f,_=var(pp,g);put('City wall',f,x,y,z,r,0,0,k)
    print('city wall',len(J('wall')),'lengths, models',len(made))
# ---- lesser buildings
def plain(k): # the building without what was written on its board
    f='C_v'+k.replace('_','')
    if not os.path.exists(B+f+'.pkl') or f not in _pl:
        m=touch.load(k);l=touch.layers(m[3])[m[4][:,0]];w=l==40;p,n,u,c,t=m
        for i in np.where((l[:-1]==42)&(l[1:]==42))[0]: # large lettered boards facing the front; the painted ornament of beams and brackets stays
            q=p[np.r_[t[i],t[i+1]]]
            if len(np.intersect1d(t[i],t[i+1]))==2 and .9<np.ptp(q[:,0])<3.2 and .3<np.ptp(q[:,1])<1.1 and abs(n[t[i,0],2])>.8 and not any(a<=u[t[i],0].mean()<=c_ and b<=u[t[i],1].mean()<=d for a,b,c_,d in AR_):w[i:i+2]=True
        _pl[f]=int(w.sum());save(f,sub(m,~w))
    return f
_pl={};AR_=list(json.load(open(land.ROOT+'/blend/art.json')).values())
ONE={'이문원':'Y_yeo','선원전':'R_seo','양지당':'W_sml','관덕정':'R_soy','집춘문':'Q_pgate','금호문':'Y_mung','단봉문':'Y_mung','즉조당':'Y_yeo','석어당':'S_hgc','경모궁 정당':'Y_yeo','육상궁':'J_ahc','선희궁':'J_sns','국사당':'B_sdg','대웅전':'J_ahc','극락전':'J_ahc','명부전':'J_sns','요사':'S_hgc','세검정':'R_che','모화관':'W_trj','재실':'S_srb'}
def size(k,_c={}):
    if k not in _c:p=touch.load(k)[0];p=p[p[:,1]>1.];_c[k]=(p[:,0].min(),p[:,0].max(),p[:,2].min(),p[:,2].max())
    return _c[k]
def rest():
    R=J('rest');n=collections.Counter()
    def fit(k,o,ov=1.15,lo=.82,hi=1.24):
        x,y,z,r,w,d=o[1:7];a=size(k);sx=min(hi,max(lo,(w+2*ov)/(a[1]-a[0])));sz=min(hi,max(lo,(d+2*ov)/(a[3]-a[2])));put('Lesser buildings',plain(k),x,y,z,r,0,0,sx,(sx+sz)/2 if .9<(sx+sz)/2<1.1 else 1.,sz);n[k]+=1
    def row(o,seed):
        x,y,z,r,w=o[1:6];m=max(1,round(w/7.2));s=w/(m*7.2);g=np.random.default_rng(seed)
        for i in range(m):a,b=loc(x,z,r,(i-(m-1)/2)*7.2*s,0);put('Lesser buildings',plain(['U_ra','U_rc','U_rb'][(i+g.integers(2))%3]),a,y,b,r,0,0,s)
        for q in(1,-1):a,b=loc(x,z,r,q*w/2,0);put('Lesser buildings','U_rf',a,y,b,r+(PI if q<0 else 0))
        n['row']+=1
    def pair(o,a,b,half): # one long building from a left and a right half
        x,y,z,r,w,d=o[1:7];s=w/(4*half)
        for k,q in((a,-1),(b,1)):u,v=loc(x,z,r,q*half*s,0);put('Lesser buildings',plain(k),u,y,v,r,0,0,s,1,min(1.05,(d+2.3)/7.2))
        n[a]+=1
    for i,o in enumerate(R['objs']):
        nm,x,y,z,r,w,d,st,l,rf=o[:10];k=next((v for q,v in ONE.items() if q in nm),None)
        if '정전' in nm and l=='guan':
            for q,m in((4.6,'J_ahc'),(-4.4,'J_ahc')):a,b=loc(x,z,r,0,q);fit(m,[nm,a,y,b,r,w,8.5])
        elif l=='gate':
            if k:fit(k,o)
            elif w<7 and d<2:fit('Q_pgate',o,.6)
            elif st=='red':fit('S_dsm',o)
            elif w>=9:fit('J_mng',o,1.6)
            else:fit('W_jjm',o)
        elif k:fit(k,o)
        elif '행랑' in nm:row(o,i)
        elif '대청' in nm:fit('U_dna',o,1.8)
        elif st=='off':
            if '내아' in nm:fit('B_srs' if w<16 else 'S_din',o)
            else:row(o,i)
        elif st=='pal' and w<=10.5:fit('Y_hg3b',o)
        elif st=='pal' and w<=14.5:fit('Y_hgb',o)
        elif st=='pal':pair(o,'Y_hg3e','Y_hg3f',4.5)
        elif w<=10.5:fit('Z_sbb',o)
        elif w<=13.5:fit('S_srb',o)
        else:row(o,i)
    print('lesser buildings',dict(n));print('boards taken off',{k:v for k,v in _pl.items() if v})
    LY={0:10,1:11,4:11,5:11,6:0,7:11,8:1,9:2,10:6,11:7,12:5,13:14,14:5,15:14,16:2,17:2,18:4,19:4,20:4,21:3,22:8,23:0,24:0,25:12,26:11,27:3,28:1,31:4}
    ps={}
    for i,q in enumerate(J('misc')):
        p,m,u=[np.array(q[k],float).reshape(-1,s) for k,s in(('p',3),('m',3),('u',2))];c=np.array(q['c'],float).reshape(-1,4);t=np.array(q['t']).reshape(-1,3);l=np.round(c[:,3]*255).astype(int);keep=(l!=40)[t[:,0]]
        if '원각사' in q['n']:l=np.where(l==40,14,l);keep[:]=True;keep&=~(p[t][:,:,0]>4).all(1)
        c[:,3]=[LY.get(v,5) for v in l];ps[q['n']]=f'C_m{i}';save(f'C_m{i}',sub((p,m/127.,u,c,t),keep))
    for nm,x,y,z,r in R['other']:
        if nm in ps:put('Lesser buildings',ps[nm],x,y,z,r)
    for a,b,c,d,h in R['hedges']:
        m=max(1,round(math.hypot(c-a,d-b)/1.1))
        for i in range(m):q=(i+.5)/m;x,z=a+(c-a)*q,b+(d-b)*q;put('Plants','T_hedge',x,float(height(x,z))-.05,z,math.atan2(-(d-b),c-a),0,0,1,h/1.15,1)
# ---- walls round compounds, small bridges
def bridge(name,L_,W): # flat slabs on two rows of stone posts, as over the side streams
    from lib import Mesh,GRAN,STONE
    m=Mesh(int(L_*10+W*100));g=m.rg;k=max(2,round(L_/2.4));xs=np.linspace(-L_/2,L_/2,k+1);nw=max(2,round(W/.62))
    for i in range(k):
        for j in range(nw):h=g.uniform(-.012,.012);m.box((xs[i]+xs[i+1])/2-(xs[i+1]-xs[i])/2+.008,-.24+h,-W/2+j*W/nw+.006,(xs[i]+xs[i+1])/2+(xs[i+1]-xs[i])/2-.008,h,-W/2+(j+1)*W/nw-.006,(GRAN,'#cfc8ba'),.02,.3)
    for i in range(1,k):
        m.box(xs[i]-.17,-.52,-W/2-.12,xs[i]+.17,-.24,W/2+.12,(GRAN,'#c2bbad'),.025,.3)
        for q in(-1,0,1)[::1 if W>2.4 else 2]:m.box(xs[i]-.17,-3.2,q*(W/2-.3)-.17,xs[i]+.17,-.52,q*(W/2-.3)+.17,(GRAN,'#b4ad9f'),.03,.4)
    for q in(-1,1):m.box(q*L_/2-.35,-2.6,-W/2-.3,q*L_/2+.35,-.25,W/2+.3,(STONE,'#b8b0a0'),.04,.4)
    save(name,touch.whole(m))
def walls():
    Dm=J('dams');n=0
    for x0,z0,x1,z1,yb,yt,th in Dm['w']:
        L=math.hypot(x1-x0,z1-z0)
        if L<.3:continue
        h=yt-yb;k,nom=('Q_w5',3.) if h>2.85 else ('U_wlb',2.8);put('Compound walls',k,(x0+x1)/2,yb-.03,(z0+z1)/2,math.atan2(-(z1-z0),x1-x0),0,0,(L+.04)/5.,float(np.clip(h/nom,.78,1.2)));n+=1
    V=[(6.4,2.4),(6.4,3.9),(10.1,2.4),(10.1,3.9),(12.5,2.4),(15.,3.)]
    for i,v in enumerate(V):bridge(f'C_br{i}',*v)
    for x,y,z,r,L,W,dp,nm in Dm['b']:
        if nm and any(q in nm for q in('혜정교','영도교')):continue
        i=min(range(len(V)),key=lambda i:abs(V[i][0]-L)*2+abs(V[i][1]-W));put('Bridges',f'C_br{i}',x,y,z,r,0,0,L/V[i][0],1,W/V[i][1])
    print('wall lengths',n,'bridges',len(Dm['b']))
# ---- what grows
PK=['pine0','pine1','zelk','oak','willow','ginkgo','fruit','jujube','juniper','shrub','azalea','hedge','grass','sward','reed','holly','veg','pepper','gourd','lotus']
def plants():
    from scipy.ndimage import distance_transform_edt
    P=np.load(CY+'plants.npy').astype(float);M=np.load(CY+'masks.npz');ij=lambda x,z:(np.clip(np.round((z-Z0)/D).astype(int),0,N-1),np.clip(np.round((x-X0)/D).astype(int),0,N-1))
    U=np.zeros((N,N),bool);H=np.array([(h[1],h[3]) for h in J('houses')]+[(q[1],q[3]) for l in J('sites').values() for q in l]);U[ij(H[:,0],H[:,1])]=True;U|=M['ln']>60;d=distance_transform_edt(~U[::4,::4])*D*4
    x,z,k=P[:,0],P[:,2],P[:,4].astype(int);i,j=ij(x,z);dist=d[np.minimum(i//4,d.shape[0]-1),np.minimum(j//4,d.shape[1]-1)];box=(x>BOX[0])&(x<BOX[1])&(z>BOX[2])&(z<BOX[3]);gr=[14.*3.4];tree=k<9;wood=tree&(dist>220);o=M['e'][i,j]>0
    y=height(x,z)-.04;use=(~box)&(k!=15)&(k!=12)&(k!=13)&((~wood)&((k<9)|(dist<120)))&(o|(k==19))
    for h in J('rest')['objs']: # nothing grows in the middle of a court
        if '대청' in h[0]:u=x-h[1];w=z-h[3];c,s=math.cos(h[4]),math.sin(h[4]);a=u*c-w*s;b=u*s+w*c;use&=~((np.abs(a)<6)&(b>2)&(b<30))
    for a in np.where(use)[0]:s=P[a,6] if P[a,6]>.05 else 1.;put('Trees' if k[a]<9 else 'Plants','T_'+PK[k[a]],x[a],P[a,1]-.04 if k[a] in(18,19) else y[a],z[a],P[a,3],0,0,s,s,s)
    # the woods on the hills: groups of trees where the page has single ones, one for about eight
    w=np.where(wood&~box)[0];c=(np.floor(x[w]/19)*4096+np.floor(z[w]/19)).astype(np.int64);u,f,m=np.unique(c,return_index=True,return_counts=True);n=0
    for a,q in zip(w[f],m):
        if q<2:put('Trees','T_'+PK[k[a]],x[a],y[a],z[a],P[a,3],0,0,P[a,6],P[a,6],P[a,6]);continue
        s=.8+.4*RG.random();put('Woods','F_%d'%(3 if k[a]>1 and k[a]!=8 else RG.integers(3)),x[a],float(y[a])-.2,z[a],RG.random()*6.28,0,0,s,s,s);n+=1
    # and beyond the reach of the page's trees
    r=np.random.default_rng(8);X=np.arange(-4600,4600,24.);A,Q=np.meshgrid(X,X);A=A.ravel()+r.uniform(-9,9,A.size);Q=Q.ravel()+r.uniform(-9,9,Q.size);ex=np.abs(P[:,[0,2]]).max(0);out=(np.abs(A)>ex[0]+5)|(np.abs(Q)>ex[1]+5);A,Q=A[out],Q[out];h=height(A,Q);e=25;g=np.hypot(height(A+e,Q)-height(A-e,Q),height(A,Q+e)-height(A,Q-e))/50;p=np.clip((g-.12)*4,0,.92);t=(h>3)&(r.random(len(A))<p)
    for a,b,c in zip(A[t],h[t],Q[t]):s=.8+.5*r.random();put('Woods','F_%d'%r.integers(4),a,b-.3,c,r.random()*6.28,0,0,s,s,s)
    print('page trees reach',ex,'trees and plants',int(use.sum()),'groups in the woods',n+int(t.sum()))
def quarter(): # the market quarter and the two markets by the gates as they were planned: goods, people, weeds
    P=json.load(open(HERE+'/plan.json'))
    for n,x,y,z,r,sx,sz in P['things']+FA['things']:put('Market',n,x,y,z,r,sx,sz)
    for n,x,y,z,r,s in P['green']:
        if n[:2]!='F_' and inside(x,z,2):put('Trees' if n[2:] in PK[:9] else 'Plants',n,x,y,z,r,0,0,s,s,s)
    for n,x,y,z,r,a,b,t,s,rate,start in P['people']+FA['people']:put('People',n,x,y,z,r,0,0,s,s,s,[*a,*b,*t,rate,start])
    for k in('C_far','C_river'):put('Ground',k,0,0,0)
    for f in sorted(os.listdir(B)):
        k=f[:-4]
        if k[:3] in('C_g','C_p') and k[3:4] in tuple('0123456789_') or k[:5] in('C_bed','C_wat','C_ban'):put('Ground',k,0,0,0)
        if k[:2]=='U_' and (k[2:6]=='jong' and k[6:].isdigit() or k in('U_nam','U_pud','U_ditch') or k[2:5]=='lit' and k[5:].isdigit() or k[2:6]=='fair' and k[6:].isdigit()):put('Ground',k,0,0,0)
WHO=dict(yangban=['yang0','yang1','yang2'],yangban_=['yang0'],official=['off0'],off=['off0'],guard=['gua0'],soldier=['gua0'],lady=['lad0','lad1'],servant=['ser0','ser1','ser2'],elder=['eld0'],merchant=['sit0','sit1'],vendor=['ven0','ven1','ven2'],buyer=['buy0','buy1','buy2'],woman=['wom0','wom1','wom2'],student=['stu0'],reader=['sit0','sit1'],boy=['boy0','boy1'],porter=['por0'],eunuch=['off0'],washer=['squ2'],girl=['boy1'],clerk=['buy0'])
_z=None
def market(x,z,p=0): # is this in one of the streets that fairs.py filled?
    global _z
    if _z is None:from scipy.spatial import cKDTree;_z=[(cKDTree(land.Gd.fine(np.array(l,float),1.)),h) for l,h in FA['zones']]
    return any(t.query((x,z))[0]<h+p for t,h in _z)
def folk(): # the people who stand in the rebuilt areas
    import plan;miss=collections.Counter();n=0
    for a in J('people')['A']:
        k,x,y,z,r,ph,ar,dy,dye=a;w=WHO.get(k)
        if not w:miss[k]+=1;continue
        if ar=='jong' and inside(x,z) or k not in('guard','soldier','official','off','eunuch') and market(x,z):continue
        g=np.random.default_rng(abs(hash((round(x,1),round(z,1))))%2**32);f=w[g.integers(len(w))];q='yang' if f[:4]=='yang' else f[:3];c=plan.DA.get(q,[(1,1,1)]);b=plan.DB.get(q,[(1,1,1)]);sk=plan.SKN.get(q);t=sk[g.integers(3)] if sk is not None else np.array([1,.97,.93])*g.uniform(.88,1.05)
        s=float(np.clip(g.normal(1,.03),.93,1.07));cl=(.075,.29,.19) if k=='eunuch' else c[g.integers(len(c))];put('People','P_'+f,x,(float(height(x,z)) if y is None else y)-.01,z,r,0,0,s,s,s,[*cl,*b[g.integers(len(b))],*[float(v) for v in t],round(1/(plan.PER.get(q,7)*g.uniform(.85,1.2)),4),float(g.random())]);n+=1
    print('people in the areas',n,'not known',dict(miss))
def lanes(): # the rest of the town: neighbours talking, people crouching, resting, minding children along the lanes; dogs, hens and pigs
    import plan;g=np.random.default_rng(1801);W=land.WD;H=J('houses');P=[(h[1],h[3],4.2 if h[0][:2] in('h0','h7','h8') else 6.) for h in H]+[(o[1],o[3],o[5]/2+1) for o in J('rest')['objs']]+[(q[1],q[3],3.) for l in J('sites').values() for q in l];from scipy.spatial import cKDTree
    A=np.array(P);T=cKDTree(A[:,:2]);S_=cKDTree(np.array([(v[0],v[2]) for (f,k),l in G.items() if f=='People' for v in l]));R=np.array([(q[0],q[1]) for q in J('ring')[0]]);from PIL import Image,ImageDraw;im=Image.new('1',(2048,2048));ImageDraw.Draw(im).polygon([((a+4096)/4,(b+4096)/4) for a,b in R],fill=1);town=np.asarray(im);n=m=0;used=[]
    def free(x,z,r=.5):
        if inside(x,z,4) or market(x,z,2.5) or land.stream(np.array([x]),np.array([z]))[0][0]<1.2:return False
        for i in T.query_ball_point((x,z),16):
            if math.hypot(A[i,0]-x,A[i,1]-z)<A[i,2]+r:return False
        return S_.query((x,z))[0]>3
    def one(f,x,z,r,size=1.):
        q='yang' if f[:4]=='yang' else f[:3];c=plan.DA.get(q,[(1,1,1)]);b=plan.DB.get(q,[(1,1,1)]);sk=plan.SKN.get(q);t=sk[g.integers(3)] if sk is not None else np.array([1,.97,.93])*g.uniform(.88,1.05);s=float(np.clip(g.normal(1,.03),.93,1.07))*size
        LANE.add(('P_'+f,round(x,2),round(z,2)));put('People','P_'+f,x,float(height(x,z))-.015,z,r,0,0,s,s,s,[*c[g.integers(len(c))],*b[g.integers(len(b))],*[float(v) for v in t],round(1/(plan.PER.get(q,7)*g.uniform(.85,1.2)),4),float(g.random())])
    STAND=['buy0','buy1','buy2','eld0','ser0','ser1','stu0','ven1','ven2','mom1','lad0','lad1','ser2'];PS=np.array([1.2,1.1,1.6,1.1,1.2,1.2,.6,.8,1.,1.1,.35,.3,.9]);PS/=PS.sum()
    for w in W['roads']:
        p=np.array(w['p'],float).reshape(-1,2);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];wd=float(w['w']);a=g.uniform(5,40)
        while a<d[-1]-3:
            x,z=np.interp(a,d,p[:,0]),np.interp(a,d,p[:,1]);x2,z2=np.interp(a+1,d,p[:,0]),np.interp(a+1,d,p[:,1]);t=math.atan2(x2-x,z2-z);inn=town[min(2047,int((z+4096)/4)),min(2047,int((x+4096)/4))];a+=g.exponential((26 if wd>=7 else 42) if inn else 130)+6;s=1 if g.random()<.5 else -1;o=s*max(.6,wd/2-.7-g.uniform(0,max(.1,wd*.12)));x,z=x+math.cos(t)*o,z-math.sin(t)*o
            if not free(x,z):continue
            u=g.random();back=t-s*PI/2 # facing the middle of the road
            if u<.52: # two to four who have stopped to talk
                k=2 if g.random()<.6 else 3 if g.random()<.7 else 4;rr=.42+.13*k;b=g.uniform(0,6.28)
                for i in range(k):
                    q=b+i*6.283/k+g.normal(0,.12);X,Z=x+math.sin(q)*rr,z+math.cos(q)*rr
                    if free(X,Z,.3):one(STAND[g.choice(len(STAND),p=PS)],X,Z,q+PI+g.normal(0,.15));n+=1
            elif u<.72:one(STAND[g.choice(len(STAND),p=PS)],x,z,back+g.normal(0,.5));n+=1
            elif u<.86:one(['squ1','squ2'][g.integers(2)],x,z,back+g.normal(0,.4));n+=1
            else:
                k=['dogs','hen','pig'][g.choice(3,p=[.35,.5,.15])]
                for i in range(1 if k!='hen' else g.integers(2,6)):
                    X,Z=x+g.normal(0,.7)*(k=='hen'),z+g.normal(0,.7)*(k=='hen');dy=(plan.DOG if k=='dogs' else plan.HEN if k=='hen' else [(1,1,1)]);sz=float(g.uniform(.9,1.1));put('People','A_'+k,X,float(height(X,Z))-.004,Z,g.uniform(0,6.28),0,0,sz,sz,sz,[*dy[g.integers(len(dy))],1,1,1,1,1,1,*plan.idle(k)]);m+=1
    print('people in the lanes',n,'animals',m)
def settle(): # nobody stands inside a floor, a wall or a trunk: feet go on the lowest surface with room for a person above it
    import touch,pickle,multiprocessing as mp;from scipy.spatial import cKDTree
    M={};C=[(k,v[:9]) for (f,k),l in G.items() if f in('Sites','Houses','City wall','Lesser buildings','Compound walls','Bridges') for v in l]+[(k,v[:9]) for (f,k),l in G.items() if k[:4]=='C_p_' for v in l];c=np.array([(v[0],v[2]) for _,v in C]);tr=cKDTree(np.array([(v[0],v[2]) for (f,k),l in G.items() if f=='Trees' for v in l]))
    def model(k):
        if k not in M:
            q=CY+'floor/'+k+'.npy'
            if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(B+k+'.pkl'):m=touch.whole(pickle.load(open(B+k+'.pkl','rb')));os.makedirs(CY+'floor',exist_ok=True);np.save(q,np.asarray(m[0],np.float32)[np.asarray(m[4]).reshape(-1,3)])
            t=np.load(q,mmap_mode='r');p=t.reshape(-1,3);lo,hi=t[...,[0,2]].min(1),t[...,[0,2]].max(1);w=(hi-lo).min(1)>1e-4;M[k]=(t[w].astype(np.float32),lo[w]-1e-3,hi[w]+1e-3,p.min(0),p.max(0))
        return M[k]
    big={k:float(np.hypot(np.abs(np.stack(model(k)[3:])[:,0]).max(),np.abs(np.stack(model(k)[3:])[:,2]).max())) for k in {k for k,_ in C}};R=np.array([big[k]*max(v[6],v[8]) for k,v in C]);cls=[np.where((R>a)&(R<=b))[0] for a,b in((0,5),(5,15),(15,40),(40,9000))];TT=[(cKDTree(c[i]),i,b) for i,b in zip(cls,(5,15,40,9000)) if len(i)]
    def hits(x,z,y): # heights of everything crossed by the plumb line, and whether it is seen from above
        o=[]
        for t,ix,b in TT:
            for j in t.query_ball_point((x,z),b):
                i=ix[j]
                if math.hypot(c[i,0]-x,c[i,1]-z)>R[i]:continue
                k,v=C[i];X,Y,Z,r,ge,gs,sx,sy,sz=v;t3,lo,hi,a,e=model(k);u=np.array([-ge,1.,-gs]);u/=np.linalg.norm(u);ax=np.array([math.cos(r),0,-math.sin(r)]);ax-=u*(ax@u);ax/=np.linalg.norm(ax);F=np.cross(ax,u);inv=np.linalg.inv(np.stack([ax*sx,u*sy,F*sz],1));p0=inv@np.array([x-X,0-Y,z-Z]);d=inv@np.array([0,1.,0]);p1=p0+d*y;q=p1[[0,2]];slant=math.hypot(d[0],d[2])*3
                if (q<a[[0,2]]-slant-.01).any() or (q>e[[0,2]]+slant+.01).any():continue
                w=np.where((lo<=q+slant).all(1)&(hi>=q-slant).all(1))[0]
                if not len(w):continue
                P=t3[w].astype(float);e1,e2=P[:,1]-P[:,0],P[:,2]-P[:,0];h=np.cross(d,e2);D=(e1*h).sum(1);D=np.where(np.abs(D)<1e-12,1e-12,D);s_=p1-P[:,0];uu=(s_*h).sum(1)/D;qq=np.cross(s_,e1);vv=(d*qq).sum(1)/D;tt=(e2*qq).sum(1)/D;ok=(uu>=0)&(vv>=0)&(uu+vv<=1);o+=[(a,b) for a,b in zip(y+tt[ok],D[ok]*np.sign(sx*sy*sz)<0)]
        return o
    def one(k,v): # new height, or None: no room here
        x,y,z=v[:3]
        if inside(x,z,4) or (round(x,2),round(z,2)) in FP:return y # these were checked by plan.py and fairs.py
        if tr.query((x,z))[0]<.55:return None
        lev=y
        for h,top in sorted(q for q in hits(x,z,y) if q[0]>y-.1):
            if h<lev+(2.6 if top else 1.55):lev=max(lev,h) # a top with nothing below it: we were inside something solid
            else:break
        if lev>y+3.5:return None
        if lev<=y+.02 and (k,round(x,2),round(z,2)) in LANE and any(lev+.3<h<lev+1.5 for a,b in((.2,.1),(-.2,.1),(0,-.2)) for h,_ in hits(x+a,z+b,y)):return None
        return lev-.01 if lev>y+.02 else y
    W=[(f,k,i) for (f,k),l in G.items() if f=='People' for i in range(len(l))];n=3;pipes=[]
    def work(a,p):p.send([one(k,G[f,k][i]) for f,k,i in W[a::n]]);p.close()
    for a in range(n):r,w=mp.Pipe(False);p=mp.get_context('fork').Process(target=work,args=(a,w));p.start();w.close();pipes.append((r,p))
    new=[None]*len(W)
    for a,(r,p) in enumerate(pipes):new[a::n]=r.recv();p.join()
    res=collections.defaultdict(list);up=0
    for (f,k,i),h in zip(W,new):
        v=G[f,k][i]
        if h is not None:up+=h>v[1]+.01;res[f,k].append((v[0],h)+v[2:])
    G.update(res);print('raised onto floors',up,'left out',sum(h is None for h in new))
LANE=set();FP={(round(p[1],2),round(p[3],2)) for p in FA['people']}
if __name__=='__main__':
    sites();houses();wall();rest();walls();plants();quarter();folk();lanes();settle();K=sorted(G);I=[];O=[];o=0
    for f,k in K:
        a=np.array([v[:9] for v in G[f,k]],np.float32);e=np.array([v[9:] for v in G[f,k]],np.float32) if f=='People' else None;a[:,:3]=np.round(a[:,:3]*1000)/1000;b=np.zeros(len(a),int) if f in('Ground','People') else ((a[:,0]+8192)//(512 if f=='Plants' else 2048)*64+(a[:,2]+8192)//(512 if f=='Plants' else 2048)).astype(int);q=np.argsort(b,kind='stable');a,b=a[q],b[q]
        for v in np.unique(b):w=np.where(b==v)[0];I.append([f,k,o+int(w[0]),len(w)])
        O.append(np.c_[a,np.zeros((len(a),11)) if e is None else e[q]] if False else a)
        if e is not None:np.save(CY+f'dye_{k}.npy',e[q])
        o+=len(a)
    A=np.concatenate(O);dye={k:np.load(CY+f'dye_{k}.npy').round(4).tolist() for f,k in K if f=='People'};np.savez_compressed(HERE+'/city.npz',a=A,index=json.dumps(I),dye=json.dumps(dye));print('copies',len(A),'groups',len(I),'models',len({k for _,k in K}),os.path.getsize(HERE+'/city.npz')>>10,'KB');print({f:sum(i[3] for i in I if i[0]==f) for f in sorted({i[0] for i in I})})
