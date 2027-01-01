import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# people, step 4: collars, ties, hair, hats, shoes on the simulated cloth; shade; compress the movement -> h/<name>_fin.pkl
import sys,pickle;sys.path[:0]=[ROOT+'/blend',ROOT+'/tools',WORK+'']
from hb import *
import people as PP_,lib,embreex
from lib import lin
from embreex import rtcore_scene as rs,mesh_construction as mc
SK=['misc','ym','mm','om','yf','mf','of','bm','bf'];CLOTH,MATL,GLZ,BRZ,WOODL,HHR=12,11,15,13,3,50
TO163=np.zeros((21,len(BN)));TO163[range(21),[BI[h] for h in HEAD]]=1
class Fin:
    def __init__(s,nm):
        s.P=P=pickle.load(open(OUT+nm+'.pkl','rb'));s.sp=P['sp'];s.k=P['k'];s.J=P['J'];s.x=P['x'];s.N=s.sp['frames'];s.G=np.array([f[1] for f in P['F']]);s.PF=np.array([f[2] for f in P['F']]);f_=OUT+nm+'_out.npz';z=np.load(f_) if os.path.exists(f_) else (lambda q:type('Z',(dict,),{'files':list(P['g'])})({g:q[g+'_a'][int(q['pre']):] for g in P['g']}))(np.load(OUT+nm+'_sim.npz'));s.g={g:dict(P['g'][g],an=np.asarray(z[g],float)) for g in z.files};s.tuck();s.parts=[];s.T=cKDTree(s.x[:NB]);s.bn=nrm(s.x[:NB],BT);s.hd=BI['head']
    def tuck(s): # keep the top of a skirt under the jacket, and trousers under a robe or jacket
        T_=s.g['top'];lo=T_['v'][:,1].min()
        for g in('skirt','pants'):
            if g not in s.g:continue
            G=s.g[g];m=np.where((G['v'][:,1]>lo-.02)&(np.abs(G['v'][:,0])<.24*s.k))[0]
            if g=='pants' and s.sp['top']['hem']>0:continue
            tor=np.where(np.abs(T_['v'][:,0])<.20*s.k)[0]
            if g=='skirt': # nothing of it can be seen well above the jacket's hem: leave that part out
                hid=np.ones(len(G['v']),bool);az=lambda q:((np.arctan2(q[:,0],q[:,2]-s.J[2][2])/np.pi+1)*12).astype(int)%24
                for f in range(s.N):
                    x=T_['an'][f][tor];e=az(x);hem=np.array([x[e==i,1].min() if (e==i).any() else 9. for i in range(24)]);hem=np.maximum.reduce([hem,np.roll(hem,1),np.roll(hem,-1)]);p=G['an'][f];hid&=p[:,1]>hem[az(p)]+.035
                G['t']=G['t'][~hid[G['t']].all(1)];print('skirt under jacket left out',int(hid.sum()))
            for f in range(s.N):
                x=T_['an'][f];n=nrm(x,T_['t']);K=cKDTree(x[tor])
                for _ in range(4):
                    p=G['an'][f][m];d,i=K.query(p,k=5);q=tor[i];w=1/(d+.003)**2;w/=w.sum(1,keepdims=True);c=np.einsum('ij,ijk->ik',w,x[q]);nn=np.einsum('ij,ijk->ik',w,n[q]);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;h=np.einsum('ij,ij->i',p-c,nn);side=np.linalg.norm((p-c)-nn*h[:,None],axis=1);z=(d[:,0]<.07)&(h>-.014);fade=np.clip(1-(side-.010)/.03,0,1)*np.clip((p[:,1]-(c[:,1]-.02))/.02,0,1);G['an'][f][m]=p-nn*((h+.014)*z*fade)[:,None]
    def fr(s,v,Wv):return np.array([lbs(v,Wv,s.P['G'],s.P['P'],s.G[f],s.PF[f]) for f in range(s.N)])
    def add(s,name,an,t,uv,col,lay,seam=None,w=None):
        if w is not None:_,fi_,iv_=np.unique(w,return_index=True,return_inverse=True);w=fi_[iv_.ravel()]
        nv=an.shape[1];c=np.zeros((nv,4));col=np.asarray(lin(col) if isinstance(col,str) else col,float);c[:,:3]=col;c[:,3]=lay;
        if lay==CLOTH and name in('top','git','edge','tie1','tie2','bow','knot','bind'):c[:,3]=44
        if lay==CLOTH and name in('pants','skirt'):c[:,3]=45
        s.parts.append(dict(n=name,an=np.asarray(an,float),t=np.asarray(t),uv=np.asarray(uv,float),c=c,w=np.arange(nv) if w is None else w))
        assert len(uv)==nv,(name,len(uv),nv)
    def one(s,name,v,t,uv,col,lay,bone):W1=np.zeros((len(v),len(BN)));W1[:,BI[bone]]=1;s.add(name,s.fr(v,W1),t,uv,col,lay)
    # bind points to the nearest place on a garment and carry them along
    def bind(s,g,p,off=None):
        G=s.g[g];v,t=G['v'],G['t'];cn=v[t].mean(1);d,i=cKDTree(cn).query(p,k=6);best=None;fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;R=[];E=np.full(len(p),1e9);B=np.zeros((len(p),3));I_=np.zeros(len(p),int);H=np.zeros(len(p))
        for k in range(6):
            q=t[i[:,k]];a,b,c=v[q[:,0]],v[q[:,1]],v[q[:,2]];n=fn[i[:,k]];h=np.einsum('ij,ij->i',p-a,n);pp=p-h[:,None]*n;e1,e2,w=b-a,c-a,pp-a;d11=(e1*e1).sum(1);d12=(e1*e2).sum(1);d22=(e2*e2).sum(1);w1=(w*e1).sum(1);w2=(w*e2).sum(1);dt=d11*d22-d12**2+1e-18;y=(d22*w1-d12*w2)/dt;z=(d11*w2-d12*w1)/dt;b_=np.c_[1-y-z,y,z];bc=np.clip(b_,-.3,1.3);bc/=bc.sum(1,keepdims=True);r=np.linalg.norm(np.einsum('ij,ijk->ik',bc,v[q])+h[:,None]*n-p,axis=1);m=r<E;E[m]=r[m];B[m]=bc[m];I_[m]=i[m,k];H[m]=h[m]
        q=t[I_];O=[]
        vn=np.array([nrm(f,t) for f in G['an']])
        for f in range(s.N):x=G['an'][f];n=np.einsum('ij,ijk->ik',B,vn[f][q]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;O.append(np.einsum('ij,ijk->ik',B,x[q])+n*H[:,None])
        return np.array(O)
    def surf(s,g,p,k=8):
        G=s.g[g];v=G['v'];n=G.setdefault('n',nrm(G['v'],G['t']));d,i=cKDTree(v).query(p,k=k);w=1/(d+.002)**2;w/=w.sum(1,keepdims=True);q=np.einsum('ij,ijk->ik',w,v[i]);m=np.einsum('ij,ijk->ik',w,n[i]);m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-9;return q+m*np.einsum('ij,ij->i',p-q,m)[:,None]*0,m
    def front(s,g,x,y,sg=1):
        G=s.g[g];v=G['v'];n=G.setdefault('n',nrm(G['v'],G['t']));m=np.where(n[:,2]*sg>.1)[0];d,i=cKDTree(v[m][:,:2]).query(np.c_[x,y],k=8);z=v[m][i][...,2]*sg;w=1/(d+.004)**2*np.exp((z-z.max(1,keepdims=True))*60);w/=w.sum(1,keepdims=True);return np.c_[x,y,(z*w).sum(1)*sg]
    def ribbon(s,g,path,prof,col,lay=CLOTH,flip=1,lift=0,n=None,name='rib',ctr=None):
        """band along a path on the garment. prof: (across, lift) pairs"""
        P_=np.asarray(path,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))];n=n or max(4,int(L[-1]/.012));u=np.linspace(0,L[-1],n);p=np.stack([np.interp(u,L,P_[:,c]) for c in range(3)],1)
        for _ in range(3):p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4
        p,m=s.surf(g,p);
        for _ in range(4):m[1:-1]=(m[:-2]+m[1:-1]*2+m[2:])/4
        m/=np.linalg.norm(m,axis=1,keepdims=True);T_=np.gradient(p,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;o=np.cross(m,T_)*flip;lf=np.broadcast_to(lift,(n,));V=[];K=len(prof)
        for j,(a,l) in enumerate(prof):q,mm=s.surf(g,p+o*a);mm=mm*.5+m*.5;mm/=np.linalg.norm(mm,axis=1,keepdims=True);V.append(q+mm*(l+lf)[:,None])
        V=np.stack(V,1).reshape(-1,3);i,j=np.meshgrid(np.arange(n-1),np.arange(K-1),indexing='ij');a=(i*K+j).ravel();t=np.r_[np.c_[a,a+1,a+K+1],np.c_[a,a+K+1,a+K]];nn=nrm(V,t)
        if np.einsum('ij,ij->i',nn,np.repeat(m,K,0)).sum()<0:t=t[:,::-1]
        cc=np.r_[0,np.cumsum(np.hypot(*np.diff(np.asarray(prof),axis=0).T))];s.add(name,s.bind(g,V),t,np.c_[np.tile(cc,n),np.repeat(u,K)]/.45,col,lay);return p
def rings(v,t): # ordered boundary loops
    e=np.sort(np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1);u,c=np.unique(e,axis=0,return_counts=True);b=u[c==1];nb={}
    for a,q in b:nb.setdefault(a,[]).append(q);nb.setdefault(q,[]).append(a)
    seen=set();R=[]
    for s in nb:
        if s in seen:continue
        L=[s];seen.add(s);c=s
        while 1:
            n=[q for q in nb[c] if q not in seen]
            if not n:break
            c=n[0];seen.add(c);L.append(c)
        R.append(L)
    return R
def armup(s,v): # height above the arm line, across the arm
    o=np.zeros(len(v))
    for sd,sg in(('L',1),('R',-1)):a,e=s.J[BONES.index('arm'+sd)],s.J[BONES.index('han'+sd)];d=(e-a)/np.linalg.norm(e-a);up=np.array([0,1.,0]);up-=d*(up@d);up/=np.linalg.norm(up);o=np.where(v[:,0]*sg>0,(v-a)@up,o)
    return o
def charts(s): # weave coordinates; vertices are doubled along the seams
    g=s.g['top'];v,t=g['v'],g['t'];(ul,al),(ur,ar)=g['arm'];J=s.J;I={q:i for i,q in enumerate(BONES)};k=s.k;S_=.45;cx=np.abs(v[:,0])
    ax=.175*k;isarm=np.where(cx>ax,np.where(v[:,0]>0,1,2),0)
    if s.sp['top']['hem']>0:isarm=np.where((np.where(v[:,0]>0,ul,ur)<.06*k)|(v[:,1]<s.J[3][1]-.62*k),0,isarm)
    else:isarm=np.where(armup(s,v)<-.115*k,0,isarm)
    ch=np.array([np.bincount(isarm[q],minlength=3).argmax() for q in t]);ta=np.arctan2(v[:,0],v[:,2]-g['cz']);R=.17*k
    key={};V=[];U=[];T_=np.zeros_like(t);C=[]
    for i,q in enumerate(t):
        c=ch[i];an=(ta if c==0 else al if c==1 else ar)[q];an=np.where(an<an.max()-PI,an+2*PI,an)
        for j in range(3):
            w=q[j];z=(w,c,an[j]>PI)
            if z not in key:key[z]=len(V);V.append(w);C.append(c);U.append((an[j]*(R if c==0 else .085*k)/S_,(v[w,1] if c==0 else (ul if c==1 else ur)[w])/S_))
            T_[i,j]=key[z]
    return np.array(V),T_,np.array(U),np.array(C)
def lib_part(s,f,xf,bone,name):
    m=lib.Mesh(3);f(m);p,n,u,c,t=m.expand()[:5] if m.inst else m.arrays();p=np.asarray(p)
    if xf is not None:p=p@xf[0].T+xf[1]
    W1=np.zeros((len(p),len(BN)));W1[:,BI[bone]]=1;s.add(name,s.fr(p,W1),t,u,(1,1,1),0);s.parts[-1]['c']=np.asarray(c,float).copy()
import inspect
_f=inspect.getsource(PP_.feet).replace('prof=[(0,1.0,-.002),(1.0,1.03,.018),(1.0,1.0,.030),(.0,.80,.044)]','prof=[(0,.96,-.002),(1.0,1.0,.016),(1.0,.99,.036),(.0,.84,.054)]').replace('l0,l1=a_.min()-.012,a_.max()+.012','l0,l1=a_.min()-.006,a_.max()+.008');exec(_f,PP_.__dict__)
def build(nm):
    s=Fin(nm);sp=s.sp;k=s.k;J=s.J;x=s.x;b=x[:NB];sx=sp['sex'];rg=np.random.default_rng(5);col=lambda h:lin(h)
    # ---- body
    vis=np.ones(NB,bool);T_all=[];
    sc=rs.EmbreeScene();[mc.TriangleMesh(sc,g['v'][g['t']].astype(np.float32)) for g in s.g.values()]
    hit=sc.run((b+s.bn*.001).astype(np.float32),s.bn.astype(np.float32),output=1);cov=(hit['primID']>=0)&(hit['tfar']<.16)&(W21[:NB,3]+W21[:NB,4]+W21[:NB,11]+W21[:NB,12]<.5)
    for f in(0,s.N//3,2*s.N//3): # and still covered while moving
        bf=s.P['F'][f][0][:NB];nf=nrm(bf,BT);s2=rs.EmbreeScene();[mc.TriangleMesh(s2,g['an'][f][g['t']].astype(np.float32)) for g in s.g.values()];h2=s2.run((bf-nf*.012).astype(np.float32),nf.astype(np.float32),output=1);cov&=(h2['primID']>=0)&(h2['tfar']<.24)
    if 'skirt' in sp:cov|=(b[:,1]<P_top(s))&(W21[:NB,[0,1,13,14,15,16]].sum(1)>.5)
    cov|=W21[:NB,17:21].sum(1)>.30
    un=~cov
    for _ in range(2):m=un[BT].any(1);un[np.unique(BT[m])]=1
    uvb=np.array([UV[u] for f,u in zip(FV,FU) if (f<NB).all()]);qv=BF;c_=uvb.mean(1);isl=(c_[:,0]>.635)&(1-c_[:,1]>.175)&(1-c_[:,1]<.86);hd=(W21[:NB,3]+W21[:NB,4]);inside=(~isl)&(hd[qv].min(1)>.9);keep=un[qv].all(1)&~inside
    for part,m in(('head',isl),('body',~isl)):
        q=qv[keep&m];u=uvb[keep&m];z={};V=[];U=[];Q=np.zeros_like(q)
        for i in range(len(q)):
            for j in range(4):
                h=(q[i,j],round(u[i,j,0],5),round(u[i,j,1],5))
                if h not in z:z[h]=len(V);V.append(q[i,j]);U.append(u[i,j])
                Q[i,j]=z[h]
        V=np.array(V);U=np.array(U);U=np.c_[U[:,0],1-U[:,1]];ly=60+SK.index(sp['skin'] if part=='head' else ('bf' if sx!='M' else 'bm'))
        if part=='head':U=(U-[HD.CROP[0],HD.CROP[1]])/[HD.CROP[2],HD.CROP[3]]
        an=np.array([f[0][V] for f in s.P['F']]);s.add(part,an,tris(Q),U,(sp['tone'],)*3,ly,w=V);s.parts[-1]['src']=V
    # ---- eyes, brows, hair, beard
    H=PM();H.J=J;H.key='m1';H.x=H.xx=x;W=W21[:NB];top=b[:,1].max();H.top=top;H.c=np.array([0,top-(.095 if sx!='C' else .088)*1.0,J[4][2]-.004]);q=qv[isl&(hd[qv].min(1)>.5)];H.tri=tuple(np.concatenate([b[q[:,a]],b[q[:,c]]]) for a,c in((0,0),(1,2),(2,3)));H.grey=sp.get('grey',0)
    HD.eyes(H,x,sp)
    if sp.get('bald'): # shaven: a shadow of stubble on the skin itself
        pt=s.parts[-2] if s.parts[-2]['n']=='head' else [q_ for q_ in s.parts if q_['n']=='head'][0];v=b[pt['src']];d=v-H.c;az=np.abs(np.degrees(np.arctan2(d[:,0],d[:,2])));el=np.degrees(np.arctan2(d[:,1],np.hypot(d[:,0],d[:,2])));h0=np.array([HD.hline(q_,'m') for q_ in az]);w_=np.clip((el-h0+3)/9,0,1)[:,None];w_*=1-np.clip((az[:,None]>70)*(az[:,None]<125)*(1-np.clip((el[:,None]-20)/8,0,1)),0,1);pt['c'][:,:3]*=1-w_*np.array([.40,.34,.29])
    else:HD.cap(H,{'M':'m','F':'f','C':'c'}[sx],lift=.0045)
    if sp.get('bald'):pass
    elif sx=='M' and sp.get('hat')!='yugeon':HD.topknot(H)
    elif sx=='F':HD.bun(H)
    elif sp.get('hat')!='yugeon':HD.braid(H)
    if sp.get('beard'):HD.beard(H,sp['beard'])
    gr=sp.get('grey',0);hairc=np.array([.055,.045,.04])*(1-gr)+np.array([.62,.60,.56])*gr
    for i,p in enumerate(H.p):
        c=p['c'].copy();ly={'misc':60,'plain':GLZ,'cloth':CLOTH,'metal':BRZ}.get(p['mat'],60);uv=p['u'].copy()
        if p['slot']==10:c=c*hairc
        if p['slot']==9:c=c*sp['tone']
        s.add('hair%d'%i,s.fr(p['v'],p['W']@TO163),p['t'],uv,c,ly)
    # ---- shoes and socks
    M=PM();sh={'boot':((.02,.019,.021),'plain'),'hye':((.05,.045,.045),'plain'),'straw':((.40,.32,.19),'straw'),None:None}[sp['shoe']];PP_.feet(M,x,J,sh,fem=sx=='F')
    for p in M.p:
        v=p['v'].copy()
        if p['mat']!='cloth' and sp['shoe']=='hye':p['c']=np.where((v[:,1]<.012)[:,None],[.8,.78,.7],p['c'])
        if p['mat']=='cloth' and sp['shoe']=='boot':p['c']=np.tile([.028,.026,.028],(len(v),1))
        s.add('foot',s.fr(v,p['W']@TO163),p['t'],p['u']/.45 if p['mat']=='cloth' else np.c_[v[:,0]+v[:,1],v[:,2]]/.64,p['c'],{'cloth':CLOTH,'plain':GLZ,'straw':MATL}[p['mat']])
    # ---- garments
    if 'pants' in s.g:
        g=s.g['pants'];v=g['v'];a=np.arctan2(v[:,0]-np.sign(v[:,0])*.09*k,v[:,2]);s.add('pants',g['an'],g['t'],np.c_[np.abs(a)*.11*k,v[:,1]]/.45,sp['pcol'],CLOTH)
        for sg in(1,-1):
            m=(np.abs(v[:,1]-.125)<.012)&(v[:,0]*sg>0);c0=v[m].mean(0);r=np.linalg.norm((v[m]-c0)[:,[0,2]],axis=1).mean()+.002;an=np.linspace(0,2*PI,25);ring=np.c_[c0[0]+np.sin(an)*r,np.full(25,.125),c0[2]+np.cos(an)*r];s.ribbon('pants',ring,[(-.011,.0),(-.010,.004),(0,.005),(.010,.004),(.011,.0)],sp.get('tie','#8a94a0') if nm not in('yangban','studentw') else '#5a7894')
    if 'skirt' in s.g:
        g=s.g['skirt'];v=g['v'];Nn=g['N'];M_=g['M'];t=g['t'];R=np.arange(len(v))//Nn;C=np.arange(len(v))%Nn;ex=np.arange(M_+1)*Nn;V=np.r_[np.arange(len(v)),ex];t=t.copy();wr=(C[t].max(1)-C[t].min(1))>Nn//2
        for i in np.where(wr)[0]:
            for j in range(3):
                if C[t[i,j]]==0:t[i,j]=len(v)+R[t[i,j]]
        uv=np.c_[np.r_[C,np.full(M_+1,Nn)]/Nn*g['circ'],np.r_[R,np.arange(M_+1)]/M_*g['len']]/.45;c=np.tile(col(sp['scol']),(len(V),1))
        if sp.get('apron'):th=V%Nn/Nn*2*PI;th=np.where(th>PI,th-2*PI,th);r=V//Nn/M_;c[(np.abs(th)<.62)&(r<.72)]=col(sp['apron'])
        s.add('skirt',g['an'][:,V],t,uv,(1,1,1),CLOTH,w=V);s.parts[-1]['c'][:,:3]=c
    g=s.g['top'];V,t,uv,ch=charts(s);c=np.tile(col(sp['tcol']),(len(V),1));(ul,_),(ur,_)=g['arm'];un=np.where(g['v'][:,0]>0,ul,ur)[V];L=un[ch>0].max()
    if sp.get('vest'):c[(ch==0)|(armup(s,g['v'])[V]<-.150*k)]=col(sp['vest'])
    if sp.get('cuffc'):c[(ch>0)&(un>L-.055)]=col(sp['cuffc'])
    elif sx=='F':c[(ch>0)&(un>L-.035)]=col('#f3efe4')
    s.add('top',g['an'][:,V],t,uv,(1,1,1),CLOTH,w=V);s.parts[-1]['c'][:,:3]=c
    if sp.get('vest'): # the arm holes of the vest are bound with a strip that hides the join
        for sg,q in((1,0),(-1,1)):
            u0,al=g['arm'][q];v=g['v'];m=(np.abs(np.abs(v[:,0])-.175*k)<.008)&(v[:,0]*sg>0)&(armup(s,v)>-.125*k);c0=v[m].mean(0);a=np.arctan2(v[m][:,1]-c0[1],v[m][:,2]-c0[2]);rr=np.hypot(v[m][:,1]-c0[1],v[m][:,2]-c0[2]);an_=np.linspace(-PI,PI,49);R_=np.array([np.median(rr[np.argsort(np.abs((a-z+PI)%(2*PI)-PI))[:5]]) for z in an_]);s.ribbon('top',np.c_[np.full(49,.175*k*sg),c0[1]+np.sin(an_)*R_,c0[2]+np.cos(an_)*R_],[(-.014,.0),(-.013,.004),(0,.005),(.013,.004),(.014,.0)],col(sp['vest'])*.9,name='bind')
    # collar: the neckline loop from the point of the V, up the left side, round the neck, down the right side
    lo=max(rings(g['v'],g['t']),key=lambda l:(np.mean(g['v'][l][:,1])>J[3][1]-.12*k)*len(l)+(np.mean(g['v'][l][:,1])>J[3][1]-.12*k)*1e4);p=g['v'][lo];i=int(np.argmin(p[:,1]+np.where(p[:,2]>J[3][2],0,9)));p=np.roll(p,-i,0)
    if p[len(p)//5,0]<0:p=np.r_[p[:1],p[:0:-1]]
    for _ in range(10):p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4
    vb=p[0].copy();e=np.linspace(0,1,8)[:-1];ex=.085*k;ey=.095*k;E_=s.front('top',vb[0]-ex*(1-e),vb[1]-ey*(1-e));rd=sp.get('round');p2=np.r_[E_,p] if not rd else p;n=len(p2);wd=(.040 if sx!='F' else .028)*k;lf=np.interp(np.arange(n)/n,[0,.5,.8,1],[.0035,.003,.001,-.002]);cc=sp.get('collar') or ('#f1ede2' if sx=='F' else sp['vest'] if 0 else sp['tcol']);cc=col(cc)*(.93 if not sp.get('collar') else 1)
    L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p2,axis=0),axis=1))];m=max(30,int(L_[-1]/.012));u=np.linspace(0,L_[-1],m);pp=np.stack([np.interp(u,L_,p2[:,c]) for c in range(3)],1);lf=np.interp(u/L_[-1],[0,.5,.8,1],[.0035,.003,.0015,-.001])
    tn=np.gradient(pp,axis=0);_,mm=s.surf('top',pp);o=np.cross(mm,tn);cen=np.array([0,J[3][1],J[3][2]]);fl=1 if ((pp-cen)[m//2]@o[m//2])>0 or o[m//2][1]<0 else -1
    s.ribbon('top',pp,[(-.010,-.007),(-.011,.002),(-.004,.0045),(wd*.5,.0055),(wd-.003,.0045),(wd,.0015),(wd,-.002)],cc,flip=fl,lift=lf,n=m,name='git')
    a,z=(int(m*.14),int(m*.90)) if not rd else(1,m-1);s.ribbon('top',pp[a:z],[(-.012,-.004),(-.013,.006),(-.006,.0085),(.009*k,.0085),(.0105*k,.006)],'#fbf9f2',flip=fl,lift=lf[a:z],n=z-a,name='dong')
    # lapel edge down to the hem, and the ribbon tie
    hem=g['v'][(np.abs(g['v'][:,0])<.12)][:,1].min();ys=np.linspace(pp[0][1]-wd*(.6 if not rd else 1.0),hem+.004,40);s.ribbon('top',s.front('top',np.linspace(pp[0][0]-.004,pp[0][0]-.02,40) if not rd else pp[0][0]-(.16*k*np.minimum(1,np.linspace(0,9,40))+.0),ys),[(-.004,.0),(-.004,.003),(.004,.0032),(.005,.0)],col(sp['tcol'])*.86,name='edge')
    if rd:official(s,sp,g,k,col)
    if not rd and not sp.get('sash'):
        kx,ky=pp[0][0]+.004,pp[0][1]-.004;Lr=(.30 if sx=='F' else .26 if sp['top']['hem']<0 else .34)*k;Lr=min(Lr,ky-hem-.01) if sx!='F' else Lr;w2=(.020 if sx!='F' else .017)*k;tc=sp.get('tiec') or (sp['tcol'] if sx!='F' else sp.get('cuffc') or '#a8443c' if nm=='woman' else sp['tcol']);G_='top'
        if sx=='F' and 0:pass
        pr=[(-w2,.001),(-w2*.6,.0075),(0,.009),(w2*.6,.0075),(w2,.001)];yy=np.linspace(ky,ky-min(Lr,ky-hem-.006),26);s.ribbon(G_,s.front(G_,kx+.02*np.sin(np.linspace(0,1.6,26)),yy),pr,tc,name='tie1');yy=np.linspace(ky,ky-min(Lr*.8,ky-hem-.012),22);s.ribbon(G_,s.front(G_,kx-.035*np.linspace(0,1,22)**.6,yy),pr,tc,lift=.003,name='tie2')
        xx=np.linspace(0,1,14);lp=s.front(G_,kx+.075*k*np.sin(xx*PI)*1.0-.0,ky+.012-.030*np.sin(xx*2*PI)*.6);s.ribbon(G_,lp,[(-w2*.8,.003),(0,.013),(w2*.8,.003)],tc,lift=.004,name='bow');a=np.linspace(0,2*PI,12);s.ribbon(G_,s.front(G_,np.array([kx-.012,kx-.004,kx+.004,kx+.012]),np.full(4,ky)),[(-w2*.8,.004),(-w2*.4,.016),(w2*.4,.016),(w2*.8,.004)],tc,n=5,name='knot')
    if sp.get('grid'):
        w_='#ece8dc';pr=[(-.0070,.001),(-.0060,.0056),(.0060,.0056),(.0070,.001)];y1=J[7][1]-.03*k;y0=hem+.012;cx=s.P['col']['crx']
        for sg in(1,-1):
            for x_ in np.arange(-2,3)*.062*k+(.0 if sg<0 else .012):
                yy=np.linspace(y1-(.16*k if sg>0 and abs(x_)<.09 else .02*k),y0,60);s.ribbon('top',s.front('top',x_*np.interp(yy,[y0,y1-.4*k],[1.55,1.]),yy,sg),pr,w_,n=70,name='grid')
        v=g['v']
        for yb in np.arange(y1-.20*k,y0+.03,-.095*k):
            a=np.linspace(0,2*PI,72);m=(np.abs(v[:,1]-yb)<.03)&(np.abs(v[:,0])<cx+.02+.16*max(0,(y1-.35*k-yb)));th=np.arctan2(v[m][:,0],v[m][:,2]-g['cz']);r=np.hypot(v[m][:,0],v[m][:,2]-g['cz']);rr=np.array([np.quantile(r[np.abs((th-q+PI)%(2*PI)-PI)<.13],.5) if (np.abs((th-q+PI)%(2*PI)-PI)<.13).any() else .16 for q in a]);rr[-1]=rr[0];s.ribbon('top',np.c_[np.sin(a)*rr,np.full(72,yb),g['cz']+np.cos(a)*rr],pr,w_,n=150,name='grid')
    if sp.get('sash'):sash(s,sp,g,k,col)
    if sp.get('kasaya'):kasaya(s,sp,g,k,col)
    if sp.get('belt') and not sp.get('sash'):
        yb=s.P.get('belty',J[7][1]-.235*k);v=g['v'];a=np.linspace(0,2*PI,64);m=np.abs(v[:,1]-yb)<.02;m&=np.abs(v[:,0])<.30*k;c0=np.array([0,yb,g['cz']]);th=np.arctan2(v[m][:,0],v[m][:,2]-g['cz']);r=np.hypot(v[m][:,0],v[m][:,2]-g['cz']);rr=np.array([np.median(r[np.abs((th-q+PI)%(2*PI)-PI)<.14]) if (np.abs((th-q+PI)%(2*PI)-PI)<.14).any() else .16 for q in a]);rr=np.minimum(rr,.21*k);p=np.c_[np.sin(a)*rr,np.full(64,yb),g['cz']+np.cos(a)*rr]
        for dy in(0,.009):s.ribbon('top',p+[0,dy,0],[(-.0048,.001),(-.0035,.0065),(0,.0085),(.0035,.0065),(.0048,.001)],sp['belt'],lay=GLZ,n=70,name='cord')
        for dx,ln in((.03,.42),(.048,.47)):
            yy=np.linspace(yb,yb-ln*k,34);pt=s.front('top',np.full(34,dx)+.01*np.sin(np.linspace(0,3,34)),yy);s.ribbon('top',pt,[(-.004,.001),(-.003,.006),(0,.0075),(.003,.006),(.004,.001)],sp['belt'],lay=GLZ,name='cord');yy=np.linspace(yb-ln*k,yb-ln*k-.11,10);s.ribbon('top',s.front('top',np.full(10,pt[-1][0]),yy),[(-.013,.001),(-.008,.010),(0,.013),(.008,.010),(.013,.001)],col(sp['belt'])*.8,name='tassel')
    if sp['mo']=='ride':drape(s,sp,k)
    # ---- head gear (built round the head joint)
    h=J[4]+np.array([0,-.004,0]);hs=(top-J[4][1])/.158;ht=sp.get('hat')
    def headpart(f,name):lib_part(s,f,(np.eye(3)*hs,h),'head',name)
    if ht:
        def band(m,y0,y1,rx,rz,mat,n=40,lean=0):
            a=np.linspace(0,2*PI,n+1);yy=np.linspace(0,1,4);G=np.stack([np.stack([np.sin(a)*rx,np.full(n+1,y0+(y1-y0)*f)+lean*np.cos(a),np.cos(a)*rz-.004],-1) for f in yy],1);m.grid(G,np.stack([np.repeat(a[:,None]*.09/.45,4,1),np.tile(yy*(y1-y0)/.45,(n+1,1))],-1),mat,cu=True)
        if ht=='gat':
            headpart(lambda m:band(m,.080,.128,.0862,.1012,(GLZ,[.013,.011,.010]),lean=.004),'mang')
            def gat(m):
                a=np.linspace(0,2*PI,61);R=.305;q=np.linspace(0,1,9);G=np.stack([np.stack([np.sin(a)*(.080+(R-.080)*f),np.full(61,.130-.020*f**2),np.cos(a)*(.088+(R-.088)*f)-.006],-1) for f in q],1);U=np.stack([np.repeat(a[:,None]*3,9,1),np.tile(q*.23,(61,1))],-1);m.grid(G,U,(HHR,[.012,.010,.009]),cu=True)
                pr=[(.082,.128),(.0805,.16),(.077,.20),(.073,.24),(.071,.272),(.066,.2745),(.03,.2755),(.001,.276)];G=np.stack([np.stack([np.sin(a)*r,np.full(61,y),np.cos(a)*r*1.07-.006],-1) for r,y in pr],1);U=np.stack([np.repeat(a[:,None]*.08,8,1),np.tile(np.array([0,.03,.07,.11,.145,.15,.19,.22]),(61,1))],-1);m.grid(G,U,(HHR+1,[.011,.0095,.009]),cu=True)
                m.tube(np.c_[np.sin(a)*R,np.full(61,.110),np.cos(a)*R-.006],.0021,(GLZ,[.010,.009,.008]),5,cap=False);m.tube(np.c_[np.sin(a)*.0815,np.full(61,.1315),np.cos(a)*.0875-.006],.0028,(GLZ,[.010,.009,.008]),6,cap=False)
                ch=(b[np.argmin(np.where((np.abs(b[:,0])<.004)&(W21[:NB,4]>.5)&(b[:,2]>J[4][2]+.05),b[:,1],9))]-h)/hs
                for sg in(1,-1):m.tube([[sg*.083,.126,.012],[sg*.0835,.06,.016],[sg*.077,.0,.026],[sg*.058,ch[1]+.022,ch[2]-.030],[sg*.030,ch[1]-.006,ch[2]-.020],[sg*.004,ch[1]-.014,ch[2]-.014]],.0030,(GLZ,[.013,.011,.010]),6,seg=.02)
                for sg in(1,-1):
                    y=np.linspace(0,1,9);P_=np.stack([sg*(.004+.020*y),ch[1]-.014-.15*y,ch[2]-.012+.035*np.sin(y*1.9)],-1);G=np.stack([P_+[-.009,0,0],P_+[0,0,.004],P_+[.009,0,0]],1);m.grid(G,np.stack([np.tile([0,.02,.04],(9,1)),np.repeat(y[:,None]*.3,3,1)],-1),(CLOTH,[.016,.014,.013]))
            headpart(gat,'gat')
        if ht=='yugeon':headpart(lambda m:(band(m,.080,.128,.0862,.1012,(GLZ,[.013,.011,.010]),lean=.004),yugeon(m,(b[np.argmin(np.where((np.abs(b[:,0])<.004)&(W21[:NB,4]>.5)&(b[:,2]>J[4][2]+.05),b[:,1],9))]-h)/hs)),'yugeon')
        if ht=='garima':headpart(garima,'garima')
        if ht in('samo','pyeong'):headpart(lambda m:(band(m,.080,.128,.0862,.1012,(GLZ,[.013,.011,.010]),lean=.004),samo(m,ht=='samo')),'samo')
        if ht in('jeonrip','beong','kkal'):
            headpart(lambda m:band(m,.080,.124,.0862,.1012,(GLZ,[.013,.011,.010]),lean=.004),'mang');ch_=(b[np.argmin(np.where((np.abs(b[:,0])<.004)&(W21[:NB,4]>.5)&(b[:,2]>J[4][2]+.05),b[:,1],9))]-h)/hs;headpart(lambda m:kkal(m,ch_) if ht=='kkal' else jeonrip(m,ch_,ht=='jeonrip'),'jeonrip')
        if ht=='band':
            headpart(lambda m:(band(m,.076,.118,.0890,.1042,(CLOTH,lin('#e9e2d0')),lean=.006),band(m,.088,.104,.0905,.1058,(CLOTH,lin('#ded6c2')),lean=.006),[m.tube([[sg*.006,.09,-.112],[sg*.02,.07,-.122],[sg*.034,.02,-.125]],[.009,.007,.010],(CLOTH,lin('#e4dcc8')),8,seg=.012) for sg in(1,-1)],m.lathe([(0,-.012),(.012,-.006),(.014,.004),(.006,.012),(0,.013)],(CLOTH,lin('#e4dcc8')),10,0,.094,-.112)),'band')
        def shade(m,pr,mat,wob=0): # hat of plaited bamboo: outer and inner side
            a=np.linspace(0,2*PI,61)
            for q,side in((0,1),(.004,-1)):G=np.stack([np.stack([np.sin(a)*max(r-q,.0005),np.full(61,y-q*.6)+wob*np.sin(a*3+1)*min(1,r/.2),np.cos(a)*max(r-q,.0005)*1.13-.006],-1) for r,y in pr],1);U=np.stack([np.repeat(a[:,None]*.30,len(pr),1),np.tile(np.r_[0,np.cumsum([math.dist(e_,f_) for e_,f_ in zip(pr,pr[1:])])]*2.2,(61,1))],-1);m.grid(G[::side],U[::side],mat if side>0 else (mat[0],np.asarray(mat[1])*.6),cu=True)
        def strings(m,x0,y0,c): # hat strings tied under the chin
            ch=(b[np.argmin(np.where((np.abs(b[:,0])<.004)&(W21[:NB,4]>.5)&(b[:,2]>J[4][2]+.05),b[:,1],9))]-h)/hs
            for sg in(1,-1):m.tube([[sg*x0,y0,.010],[sg*.0835,.06,.016],[sg*.077,.0,.026],[sg*.058,ch[1]+.022,ch[2]-.030],[sg*.030,ch[1]-.006,ch[2]-.020],[sg*.004,ch[1]-.014,ch[2]-.014],[sg*.010,ch[1]-.075,ch[2]-.012]],.0028,c,6,seg=.02)
        if ht=='paeraengi':headpart(lambda m:(band(m,.080,.120,.0862,.1012,(CLOTH,lin('#d6cbb0')),lean=.004),shade(m,[(.190,.112),(.155,.120),(.118,.126),(.0945,.130),(.0940,.150),(.0925,.185),(.086,.222),(.071,.254),(.046,.272),(.018,.279),(.001,.280)],(MATL,lin('#c4a468')),.004),strings(m,.086,.126,(CLOTH,lin('#8a7a5c')))),'paeraengi')
        if ht=='songnak':headpart(lambda m:(band(m,.080,.120,.0862,.1012,(CLOTH,lin('#c9c4b6')),lean=.004),shade(m,[(.114,.064),(.111,.105),(.103,.155),(.088,.200),(.064,.238),(.036,.262),(.001,.272)],(MATL,lin('#8a6a44')),.003)),'songnak')
        if ht=='satgat':headpart(lambda m:(band(m,.080,.120,.0862,.1012,(CLOTH,lin('#d6cbb0')),lean=.004),shade(m,[(.330,.078),(.270,.124),(.200,.178),(.130,.232),(.070,.278),(.030,.304),(.001,.312)],(MATL,lin('#b3945a')),.006),strings(m,.092,.200,(CLOTH,lin('#8a7a5c')))),'satgat')
    if sp.get('back'): # back-frame of a porter (jige) with its load, borne by straw straps
        from goods import jar
        cq=s.P['col'];ys=cq['sh'][1];y0=ys-.93*k;z0=cq['wz']-cq['crz']-.052;Wd=(3,lin('#c09a6c'));Rp=(MATL,lin('#b89a5c'));r3=np.random.default_rng(7);at=lambda x_,y_,d_:[x_,y0+y_,z0-d_]
        def frame(m):
            for sg in(1,-1):m.tube([at(sg*.25,0,.03),at(sg*.175,.5,.0),at(sg*.085,1.12,.0)],[.024,.022,.016],Wd,8,seg=.12);m.tube([at(sg*.205,.34,.0),at(sg*.21,.42,.25),at(sg*.215,.50,.47)],[.020,.018,.011],Wd,7,seg=.1)
            [m.box(-w_,y0+y_,z0-.013,w_,y0+y_+.034,z0+.011,Wd,.005) for y_,w_ in((.32,.215),(.62,.165),(.92,.115))];m.box(-.15,y0+.40,z0+.006,.15,y0+.84,z0+.034,Rp,.012)
            if sp['back']=='wood':
                for i in range(46):
                    q=i%6;w_=i//6;c_=.085+q*.062+r3.normal(0,.008);y_=.425+w_*.066+.055*c_/.4+r3.normal(0,.008);L_=r3.uniform(.30,.45);r_=r3.uniform(.011,.026);t_=np.linspace(-1,1,5);m.tube([at(e_*L_+r3.normal(0,.01),y_+r3.normal(0,.012),c_+r3.normal(0,.012)) for e_ in t_],np.array([.75,1,1,.95,.7])*r_,(3,lin(['#c8a888','#dcc09a','#a88c70','#e6cda8'][i%4])),6)
            elif sp['back']=='bales': # two straw sacks of rice
                import straw as St;[m.scatter(St.seom(j),[np.eye(3)*.82],[(0,y0+.555+.215*j,z0-.24)],.06,cols=[lin('#d4bc86')]) for j in(0,1)]
            elif sp['back']=='brush': # high load of pine twigs and dry grass for the kitchens
                for i in range(260):
                    a_=r3.uniform(0,2*PI);rr_=math.sqrt(r3.random())*.27;c=np.array([0,y0+.86+rr_*math.sin(a_)*1.35,z0-.32+rr_*math.cos(a_)]);d=np.array([1,r3.normal(0,.14),r3.normal(0,.14)]);L_=r3.uniform(.34,.60);e=r3.normal(0,.03,3);r_=r3.uniform(.0035,.010);m.tube([c-d*L_+e+[r3.normal(0,.04),0,0],c+[0,r3.normal(0,.02),0],c+d*L_-e],[r_*.4,r_,r_*.35],(3 if i%3 else MATL,lin(['#8a7450','#a08a5c','#6e5c3e','#b09a68','#7c7a48'][i%5])),4,cap=False)
            else:
                for x_,y_,H_ in((-.265,.40,.38),(0,.40,.40),(.265,.40,.37),(-.14,.775,.33),(.14,.775,.34)):jar(m,x_,z0-.235,H_,y0+y_,lid=False)
            TP=dict(bales=.97,brush=1.24).get(sp['back'],1.10)
            for x_ in(-.17,.17):m.tube([at(x_,.42,.03),at(x_*1.02,.925,.06) if sp['back']=='wood' else at(x_,TP,.08),at(x_*1.05,.955,.36) if sp['back']=='wood' else at(x_,TP+.02,.30),at(x_*1.05,.47,.47)],.0065,Rp,6,seg=.06)
        lib_part(s,frame,None,'spine02','jige')
        for sg in(1,-1):
            f_=np.linspace(0,1,14);X_=sg*(.088+.062*f_**1.2)*k;Y_=ys+(.030-.255*f_)*k;p_=s.front('top',X_,Y_);s.ribbon('top',p_,[(-.019,.002),(-.014,.011),(0,.014),(.014,.011),(.019,.002)],'#b89a5c',lay=MATL,name='strap')
            q_=p_[0];lib_part(s,lambda m:m.tube([q_+[0,.004,.004],[q_[0]*1.02,ys+.062*k,cq['wz']+.035],[q_[0]*1.06,ys+.060*k,cq['wz']-.03],at(q_[0]*1.1,(ys+.01-y0),-.012)],[.013,.014,.014,.012],Rp,8,seg=.02),None,'spine02','strapback')
    if sp.get('scarf'):
        H2=PM();H2.__dict__.update({a_:c for a_,c in H.__dict__.items() if a_!='p'});HD.cap(H2,'f',lift=.012);p=H2.p[0];s.add('scarf',s.fr(p['v'],p['W']@TO163),p['t'],np.c_[p['v'][:,0]*1.2,p['v'][:,1]+p['v'][:,2]]/.45,sp['scarf'],CLOTH)
    if sp.get('load'):
        from goods import basket
        def ring(m):a=np.linspace(0,2*PI,33);m.tube(np.c_[np.sin(a)*.062,np.full(33,.170)+.006*np.sin(a*2),np.cos(a)*.066-.006],.021,(CLOTH,lin('#c8a878')),12,cap=False)
        def bundle(m): # belongings knotted into a square of cloth
            ring(m);a=np.linspace(0,2*PI,61);pr=[(.02,.183),(.105,.186),(.168,.215),(.194,.262),(.193,.305),(.165,.348),(.112,.378),(.060,.392),(.028,.402)];G=np.stack([np.stack([np.sin(a)*r*(1+.030*np.sin(a*4+j*.5)+.018*np.sin(a*9+j)*(j/8)),np.full(61,y)+.007*np.sin(a*3+j),np.cos(a)*r*.96*(1+.025*np.cos(a*5+j*.7))-.006],-1) for j,(r,y) in enumerate(pr)],1);cl=(CLOTH,lin(sp.get('loadc','#5d6b80')));m.grid(G,np.stack([np.repeat(a[:,None]*.35,9,1),np.tile(np.array([p_[1]*2 for p_ in pr]),(61,1))],-1),cl,cu=True)
            m.lathe([(0,-.012),(.024,-.006),(.030,.008),(.018,.022),(0,.026)],cl,12,0,.400,-.006);[m.tube([[sg*.012,.408,-.006],[sg*.055,.432,.012],[sg*.098,.418,.030],[sg*.125,.392,.034]],[.012,.019,.017,.006],cl,8,seg=.012) for sg in(1,-1)]
        def jar_(m): # water jar with two ears, on a ring of cloth
            ring(m);q=(GLZ,lin('#3a2417'));m.lathe([(0,.183),(.090,.183),(.112,.200),(.146,.250),(.160,.300),(.156,.345),(.130,.385),(.116,.398),(.124,.408),(.128,.416),(.120,.420),(.108,.412),(.104,.395),(0,.392)],q,36,0,0,-.006,sc=.5);[m.tube([[sg*.150,.352,.02],[sg*.185,.345,.0],[sg*.186,.318,-.02],[sg*.158,.306,-.03]],.011,q,8,seg=.01) for sg in(1,)]
        def bask(m):
            a=np.linspace(0,2*PI,33);m.tube(np.c_[np.sin(a)*.062,np.full(33,.170)+.006*np.sin(a*2),np.cos(a)*.066-.006],.021,(CLOTH,lin('#c8a878')),12,cap=False);basket(m,0,-.006,.215,.125,.183,(GLZ,'#6a8a3c'))
            r2=np.random.default_rng(2)
            for i in range(15):a_=r2.random()*6.28;r=math.sqrt(r2.random())*.14;q=.034+.014*r2.random();m.lathe([(0,0),(q*.7,.008),(q,q*.6),(q*.92,q*1.2),(q*.5,q*1.62),(0,q*1.68)],(GLZ,lin(['#7f9a48','#d8d2b8','#a8b868','#b8532f','#8aa24c'][i%5])),14,math.sin(a_)*r,.285+.012*r2.random(),math.cos(a_)*r-.006)
        def greens(m): # flat basket heaped with leaves and white radishes
            ring(m);basket(m,0,-.006,.155,.13,.183);r2=np.random.default_rng(4)
            for i in range(9):a_=r2.random()*6.28;d=np.array([math.sin(a_),.25,math.cos(a_)]);c=np.array([0,.325+.012*(i%3),-.006]);m.tube([c-d*.12,c-d*.04,c+d*.07,c+d*.11],[.006,.024,.026,.012],(GLZ,lin('#e4e0cc')),9)
            for i in range(54):
                a_=r2.random()*6.28;q=r2.uniform(.02,.12);d=np.array([math.sin(a_),0,math.cos(a_)]);n_=np.array([d[2],0,-d[0]]);u=np.linspace(0,1,6)[:,None];L_=r2.uniform(.09,.17);c=np.array([0,.325,-.006])+d*q+u*L_*d+np.c_[0*u,.07*np.sin(u*2.6)+.03*r2.random(),0*u];w_=(.034*np.sin(.35+u*2.5)).clip(.004);G=np.stack([c-n_*w_,c+[0,-.006,0],c+n_*w_],1)
                cl=(CLOTH,lin(['#8aa84c','#9cb85e','#7a9a42','#b0c070'][i%4]));uv_=np.stack([np.tile([0,.05,.1],(6,1)),np.repeat(u*.2,3,1)],-1);m.grid(G,uv_,cl);m.grid(G-[0,.004,0],uv_,cl,flip=True)
        load=dict(basket=bask,bundle=bundle,jar=jar_,greens=greens)[sp['load']]
        headpart(load,'load')
    if sp.get('baby'): # child bound to the back in a quilted wrap
        cq=s.P['col'];ys=cq['sh'][1];zb=cq['wz']-cq['crz'];Qc=(CLOTH,lin('#7c3f46'));Qb=(CLOTH,lin('#e4dcc8'));a=np.linspace(0,2*PI,73)
        def wrap(m): # goes round both, highest behind the child's shoulders
            back=np.clip(-np.cos(a),0,1)**1.5;rx=cq['crx']+.045;R=[]
            for t_ in np.linspace(0,1,12):
                y=ys-.175*k-(.095+.175*np.clip(back*1.6,0,1))*k*t_+back*(.085*k)*(1-t_);b_=.145*math.sin(.45+t_*2.3)*back;R.append(np.stack([np.sin(a)*(rx+.012*np.sin(a*9)*back+.02*back),y,cq['wz']+np.cos(a)*(cq['crz']+.034)-b_],-1))
            m.grid(np.stack(R,1),np.stack([np.repeat(a[:,None]*.35,12,1),np.tile(np.linspace(0,.7,12),(73,1))],-1),Qc,cu=True);m.tube(R[0],.009,Qb,7,cap=False)
            for y_ in(.24,.275):m.tube(np.c_[np.sin(a)*(rx+.012+.02*back),ys-y_*k+.03*back,cq['wz']+np.cos(a)*(cq['crz']+.047)-.150*back],.012,Qb,7,cap=False)
        lib_part(s,wrap,None,'spine02','wrap')
        d=pickle.load(open(OUT+'girl_fin.pkl','rb'));p=d['mu']+np.tensordot(d['W'][0],d['B'],1);l=np.floor(d['c'][:,3]);tt=d['t'];co=(l>=60)&(l<=67);y1=p[l==64,1].max();yn=y1-.215;ok=co&(p[:,1]>yn);from scipy.sparse import coo_matrix as cm;from scipy.sparse.csgraph import connected_components as cc;_,cn=cc(cm((np.ones(len(tt)*3),(tt.ravel(),tt[:,[1,2,0]].ravel())),(len(p),len(p))),False);ok&=~np.isin(cn,np.unique(cn[(p[:,2]<-.1)&(l==60)]));tt=tt[ok[tt].all(1)];i=np.unique(tt);r=np.full(len(p),-1);r[i]=np.arange(len(i));q=p[i];ce=np.array([0,y1-.10,np.median(q[:,2])]);from mh import rot as R_
        M=R_([1,0,0],math.radians(-4))@R_([0,0,1],math.radians(9))@R_([0,1,0],math.radians(78))@R_([1,0,0],math.radians(8));q=(q-ce)@M.T*.83+[0.,ys-.062*k,zb-.108];W1=np.zeros((len(q),len(BN)));W1[:,BI['spine02']]=1;s.add('babyhead',s.fr(q,W1),r[tt],d['uv'][i],(1,1,1),0);s.parts[-1]['c']=d['c'][i].copy()
    # ---- things in the hand: placed in the first frame of the loop, then tied to the hand
    jv=np.array([joint(s.P['v'],q['name']) for q in BN])
    def held(f,sd,name,deep=.026): # deep: how far before the palm it lies
        wi=BI['wrist.'+sd];fi=BI['finger3-1.'+sd];o=s.PF[0][wi]*.32+s.PF[0][fi]*.68;d=s.PF[0][fi]-s.PF[0][wi];d/=np.linalg.norm(d);o=o+s.G[0][wi]@PALM(jv,sd)*deep;ts=s.G[0][wi]@(jv[BI['finger2-1.'+sd]]-jv[BI['finger5-1.'+sd]]);s.ts=ts/np.linalg.norm(ts);m=lib.Mesh(3);f(m,o,d);p,_,u,c,t=m.arrays();R=s.G[0][wi]@s.P['G'][wi].T;pa=(p-s.PF[0][wi])@R+s.P['P'][wi];W1=np.zeros((len(p),len(BN)));W1[:,wi]=1;s.add(name,s.fr(pa,W1),t,u,(1,1,1),0);s.parts[-1]['c']=np.asarray(c,float).copy()
    if sp.get('fan'):held(lambda m,o,d:m.tube([o+d*.018-s.ts*.085,o+d*.020,o+d*.034+s.ts*.10,o+d*.044+s.ts*.20],[.0085,.0095,.0115,.013],(WOODL,lin('#b88a4c')),8,seg=.03),sp['fan'],'fan') # folded, upright in the fist
    if sp.get('spear'):held(spear,sp['spear'],'spear')
    if sp.get('club'):held(lambda m,o,d:m.tube([[o[0]+.004,.22,o[2]+.032],[o[0],o[1],o[2]+.032],[o[0]-.004,2.02,o[2]+.032]],[.013,.017,.022],(WOODL,lin('#9c2a1c')),10,seg=.10),sp['club'],'club')
    if sp.get('leaf'):held(leaf,sp['leaf'],'leaf')
    if sp.get('paper'):
        ha=[(s.PF[0][BI['wrist.'+q]]+s.PF[0][BI['finger3-1.'+q]])/2 for q in 'LR'];mid=(ha[0]+ha[1])/2;wd=abs(ha[0][0]-ha[1][0])/2+.03;held(lambda m,o,d:sheet(m,mid+[0,.035,.05],wd),'R','paper',0)
    if sp.get('box'): # writing box, or papers tied up in a cloth, carried before the body
        ha=[s.PF[0][BI['finger3-1.'+q]] for q in 'LR'];mid=(ha[0]+ha[1])/2;hw=abs(ha[0][0]-ha[1][0])/2-.022;q=np.linalg.inv(s.G[0][BI['spine02']]@s.P['G'][BI['spine02']].T);lib_part(s,lambda m:papers(m,mid,hw,sp['box']),(q,s.P['P'][BI['spine02']]-q@s.PF[0][BI['spine02']]),'spine02','box')
    if sp.get('sling'): # cloth strap over the shoulders down to the poles
        cq=s.P['col']
        for sd in 'LR':
            sg=1 if sd=='L' else -1;ha=s.PF[0][BI['finger3-1.'+sd]];q=np.linalg.inv(s.G[0][BI['spine02']]@s.P['G'][BI['spine02']].T);ha=q@(ha-s.PF[0][BI['spine02']])+s.P['P'][BI['spine02']];y0=cq['sh'][1];w0=cq['wz'];z1=cq['crz'];top=[sg*.095*k,y0+.052*k,w0-.005]
            for pt in([top,[sg*.12*k,y0-.02*k,w0+z1+.030],[sg*.19*k,y0-.22*k,w0+z1+.034],[ha[0]-sg*.01,ha[1]+.20,ha[2]+.05],[ha[0],ha[1]-.01,ha[2]+.02]],[top,[sg*.11*k,y0-.02*k,w0-z1-.035],[sg*.17*k,y0-.22*k,w0-z1-.040],[ha[0]-sg*.01,ha[1]+.20,ha[2]-.07],[ha[0],ha[1]-.01,ha[2]-.02]]):lib_part(s,lambda m:m.tube(pt,[.012,.011,.011,.010,.010],(CLOTH,lin('#c9bfa2')),6,seg=.03),None,'spine02','sling')
    along=lambda d,k:(lambda a:a/np.linalg.norm(a))(d+s.ts*k) # what is held lies aslant in the hand and comes out beside the thumb
    if sp.get('paddle'):held(lambda m,o,d:(lambda o,a:(m.tube([o-a*.09,o+a*.10],[.013,.015],(WOODL,lin('#a8845a')),8,seg=.03),m.beam(o+a*.09,o+a*.40,.085,.022,(WOODL,lin('#b08c60')))))(o+d*.012,along(d,.75)),sp['paddle'],'paddle')
    if sp.get('bowl'):
        held(lambda m,o,d:m.lathe([(0,0),(.030,.0),(.032,.012),(.055,.030),(.066,.058),(.067,.072),(.063,.071),(.058,.050),(.045,.046),(0,.046)],(GLZ,lin('#d8d4c4')),24,o[0]-.004,o[1]+.030,o[2]+.02),'L','bowl',0)
        held(lambda m,o,d:(lambda o,a:(m.tube([o-a*.06,o+a*.05,o+a*.15],[.004,.0045,.0035],(BRZ,lin('#c8a860')),7),m.tube([o+a*.145,o+a*.165,o+a*.195],[.006,.017,.008],(BRZ,lin('#c8a860')),9)))(o+d*.02,along(d,.8)),'R','spoon')
    if sp.get('cane'):held(lambda m,o,d:m.tube([[o[0],o[1]+.09,o[2]+.03],[o[0]+.003,o[1]-.2,o[2]+.032],[o[0]-.004,.4,o[2]+.03],[o[0],.0,o[2]+.03]],[.013,.0125,.0115,.010],(WOODL,lin('#8a6238')),9,seg=.06),sp['cane'],'cane')
    return s
def drape(s,sp,k): # skirts of the robe of a rider: they lie over the saddle, the thighs and the horse's back and hang down in folds. Points of the first moment, tied to the hips
    I={q:i for i,q in enumerate(BONES)};J=red(s.G[0],s.PF[0]);hp=(J[13]+J[14])/2;x0=s.P['F'][0][0][:NB];cr=float(x0[(np.abs(x0[:,0])<.02)&(np.abs(x0[:,2]-hp[2])<.10)][:,1].min());top=cr+.004;s.P['crotch']=cr
    def cap(p,a,b,r0,r1):d=b-a;h=np.clip((p-a)@d/(d@d),0,1);return np.linalg.norm(p-a-h[:,None]*d,axis=1)-(r0+(r1-r0)*h)
    def f(p):
        x,y,z=p.T;e=(np.sqrt((x/.262)**2+((y-(top-.27))/.27)**2)-1)*.26;m=np.maximum(e,np.maximum(z-.34,-.52-z)) # the horse with its cloths
        for q in(13,14):m=smin(m,cap(p,J[q],J[q+2],.105*k,.078*k),.05);m=smin(m,cap(p,J[q+2],J[q+4],.080*k,.075*k),.04)
        m=smin(m,cap(p,hp-[.05,0,0],hp+[.05,.10,0],.150*k,.145*k),.05);a=np.arctan2(x,z-hp[2]);h=np.clip((hp[1]+.05-y)/.45,0,1);return m-.020-h*(.014*np.sin(a*15+3*np.sin(a*3))+.010*np.sin(a*27+y*4)+.012)
    lo=np.array([-.62,top-.55,-.60]);hi=np.array([.62,hp[1]+.16,.62]);h=.014;D,_=field(f,lo,hi,h);v,t,_,_=marching_cubes(D,0);v=v*h+lo;n=nrm(v,t);n=n if f(v[:400]+n[:400]*.01).mean()>f(v[:400]).mean() else -n;t=t if ((np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]))*n[t[:,0]]).sum()>0 else t[:,::-1];v=lap(v,t,2)
    kn=min(J[15][1],J[16][1]);a=np.arctan2(v[:,0],v[:,2]-hp[2]);hem=np.where(np.abs(a)<PI/2,kn-.20,kn-.12)+.02*np.sin(a*5)
    for g in(v[:,1]-hem,):v,t,_=clip(v,t,g)
    v,t,_=clip(v,t,v[:,2]+.46);v,t,_=clip(v,t,hp[1]+.13-v[:,1]);split=np.minimum(np.abs(v[:,0])-.012,1)*1.;v,t,_=clip(v,t,np.where((v[:,2]>.10)&(v[:,1]<top+.10),np.abs(v[:,0])-.010-.10*np.clip(v[:,2]-.12,0,1),.01));v,t,_=clip(v,t,.36-np.where(np.abs(v[:,0])<.17,v[:,2]*1.0,-1))
    q=np.linalg.inv(s.G[0][BI['root']]@s.P['G'][BI['root']].T);r=(v-s.PF[0][BI['root']])@q.T+s.P['P'][BI['root']];a=np.arctan2(v[:,0],v[:,2]-hp[2]);s.one('edge',r,t,np.c_[a*.28,np.hypot(v[:,0],v[:,1]-hp[1])]/.45,sp['tcol'],CLOTH,'root')
def leaf(m,o,d): # plantain leaf fan on a long handle, carried upright behind a man of the highest rank
    x,z=o[0],o[2]+.032;m.tube([[x+.004,.55,z],[x,1.4,z],[x-.002,2.25,z]],[.013,.014,.011],(WOODL,lin('#7c3a20')),9,seg=.1);u=np.linspace(0,1,25);w=.26*np.sin(np.clip(u*1.02,0,1)**.62*PI)**.75+.004;y=2.16+u*.98;zc=z-.16*u**2;c=lin('#4f7a4a')
    for f in(1,-1):
        q=np.linspace(-1,1,13);G=np.stack([np.stack([x+w*a,y+.05*abs(a)*(1-u),zc+f*.004+.035*a*a*(w/.26)+.006*np.sin(u*46-abs(a)*7)*abs(a)],-1) for a in q],1);m.grid(G,np.stack([np.tile(q*.3,(25,1)),np.repeat(u[:,None]*.98,13,1)],-1),(CLOTH,c),cu=True,flip=f<0)
    m.tube(np.c_[np.full(25,x),y,zc+.010],[.011]*20+[.009,.007,.005,.004,.003],(CLOTH,lin('#c8b870')),6)
    for sg in(1,-1):m.tube(np.c_[x+sg*w,y+.05*(1-u),zc+.035*(w/.26)],.006,(CLOTH,lin('#a8322a')),5)
def sheet(m,c,w): # a petition: one sheet of paper with lines of writing
    n=9;q=np.linspace(-1,1,n);v=np.linspace(0,1,8);W_=(CLOTH,lin('#efe8d2'))
    P=lambda a,b,l:np.stack([c[0]+a*w,c[1]+.012*np.cos(a*2.)+.10*b-.10*(1-b)**2+l*.9,c[2]-.10+.30*b+0*a],-1)
    for f in(1,-1):G=np.stack([P(q,b,f*.0012) for b in v],1);m.grid(G,np.stack([np.repeat(q[:,None]*.2,8,1),np.tile(v*.3,(n,1))],-1),W_,flip=f<0)
    r=np.random.default_rng(3)
    for i in range(7):
        a=.80-i*.24;b=.92
        while b>(.12 if i<5 else .55):h=r.uniform(.03,.05);m.tube([P(np.array(a+r.uniform(-.03,.03)),b,.0025),P(np.array(a+r.uniform(-.03,.03)),b-h,.0025)],r.uniform(.0018,.0032),(GLZ,[.02,.02,.02]),4,cap=False);b-=h+.016
def papers(m,c,w,kind):
    x,y,z=c
    if kind==1: # lacquered document box with brass corners, tied with a cord
        L=(GLZ,lin('#3c1610'));m.push(x,y-.075,z+.02);m.box(-w,0,-.125,w,.115,.125,L,.006);m.box(-w-.004,.115,-.129,w+.004,.150,.129,L,.006)
        for sx in(-1,1):
            for sz in(-1,1):m.box(sx*w-.024*(sx>0)-.004*(sx<0),.10,sz*.127-.024*(sz>0)-.003*(sz<0),sx*w+.024*(sx<0)+.004*(sx>0),.130,sz*.127+.024*(sz<0)+.003*(sz>0),(BRZ,lin('#c8a050')),.002)
        for a in(-.10,.10):m.tube([[a,.153,-.131],[a,.154,.131],[a,-.002,.128]],.0045,(CLOTH,lin('#a83a2c')),6,seg=.05)
        m.pop();return
    m.push(x,y-.075,z+.02);r=np.random.default_rng(8)
    for i in range(9):h=i*.017;e=r.uniform(-.008,.008,2);m.box(-w+.004+e[0],h,-.13+e[1],w-.004+e[0],h+.015,.13+e[1],(CLOTH,lin('#e6dcc0') if i%4 else lin('#38506a')),.002)
    for a in(-.09,.09):m.tube([[a,-.004,-.136],[a,.158,-.136],[a,.158,.136],[a,-.004,.136]],.005,(CLOTH,lin('#4a6a8a')),6,seg=.05)
    m.pop()
def yugeon(m,ch): # student's cap of black cloth: round at the brow, folded to a flat ridge above, its corners standing out at the back
    a=np.linspace(0,2*PI,73);blk=(CLOTH,[.020,.018,.019]);Y=[.078,.082,.100,.125,.150,.172,.192,.208,.219,.224];t=np.clip((np.array(Y)-.135)/.089,0,1);e=t*t*(3-2*t);R=[]
    for y,q in zip(Y,e):
        rx=.0925+(.108-.0925)*q;x=np.sin(a);z=np.cos(a);rz=np.where(z>0,.1085,.1235)*(1-q)+.010*q;p=1-.35*q;R.append(np.stack([np.sign(x)*np.abs(x)**p*rx,np.full(73,y)+.012*np.cos(a)*(1-q)+.010*q*np.abs(x)**3,np.sign(z)*np.abs(z)**(1+.5*q)*rz-.004-.030*q+.004*np.sin(a*5)*q*(1-q)],-1))
    G=np.stack(R,1);U=np.stack([np.repeat(a[:,None]*.09/.45,len(Y),1),np.tile(np.array(Y)/.45,(73,1))],-1);m.grid(G,U,blk,cu=True)
    m.tube(np.c_[np.sin(a)*.0925,np.full(73,.081)+.012*np.cos(a),np.cos(a)*np.where(np.cos(a)>0,.1095,.1245)-.004],.0032,blk,6,cap=False)
    for sg in(1,-1): # corner: a flat, pointed ear folded back from the side
        P=np.array([[sg*.092,.212,-.034],[sg*.098,.150,-.050],[sg*.130,.190,-.070],[sg*.146,.206,-.080]])
        for f in(1,-1):
            n=5;q=np.linspace(0,1,n);top_=P[0]+(P[3]-P[0])*q[:,None];bot=P[1]+(P[3]-P[1])*q[:,None];mid=(top_+bot)/2+np.array([0,0,f*.007])*(1-q[:,None]);m.grid(np.stack([top_,mid,bot],1),np.stack([np.repeat(q[:,None]*.2,3,1),np.tile([0,.08,.16],(n,1))],-1),blk,flip=(f*sg>0))
        m.tube([[sg*.0885,.088,-.006],[sg*.0835,.04,.008],[sg*.077,.0,.024],[sg*.058,ch[1]+.022,ch[2]-.030],[sg*.030,ch[1]-.006,ch[2]-.020],[sg*.004,ch[1]-.014,ch[2]-.014]],.0030,blk,6,seg=.02)
        y=np.linspace(0,1,7);P_=np.stack([sg*(.004+.018*y),ch[1]-.014-.12*y,ch[2]-.012+.035*np.sin(y*1.9)],-1);m.grid(np.stack([P_+[-.006,0,0],P_+[0,0,.004],P_+[.006,0,0]],1),np.stack([np.tile([0,.02,.04],(7,1)),np.repeat(y[:,None]*.3,3,1)],-1),blk)
def garima(m): # folded black silk that women physicians wore over the hair: flat on the crown, hanging to the nape
    P=np.array([[.128,.088,.050],[.160,.066,.064],[.181,.020,.074],[.184,-.030,.080],[.166,-.080,.084],[.120,-.120,.086],[.055,-.140,.088],[-.010,-.146,.090],[-.055,-.146,.092]]);u=np.linspace(0,1,33);t=np.linspace(0,1,9);c=np.stack([np.interp(u,t,P[:,i]) for i in range(3)],1);n=15;q=np.linspace(-1,1,n);blk=(CLOTH,[.022,.018,.026])
    for _ in range(4):c[1:-1]=(c[:-2]+2*c[1:-1]+c[2:])/4
    b=np.clip((u-.45)/.25,0,1)
    for f in(1,-1):
        G=np.stack([np.stack([a*c[:,2],c[:,0]-(1-b)*.052*abs(a)**2.4+f*.0022*(1-b),c[:,1]+b*.050*abs(a)**2.2+.004*b*np.sin(a*7+u*3)-f*.0022*b],-1) for a in q],1);m.grid(G,np.stack([np.tile(q*.18,(33,1)),np.repeat(u[:,None]*.75,n,1)],-1),blk,cu=True,flip=f<0)
    for a in(-1,1):m.tube(np.c_[a*c[:,2],c[:,0]-(1-b)*.052,c[:,1]+b*.050],.0032,blk,5)
    m.tube(np.c_[q*c[0,2],c[0,0]-.052*np.abs(q)**2.4,np.full(n,c[0,1])],.0036,(CLOTH,lin('#5a2a4a')),6)
def samo(m,wings=True): # black gauze hat of an official: low front, higher rounded back, two stiff wings
    a=np.linspace(0,2*PI,49);pr=[];blk=(GLZ,[.016,.015,.016])
    def shell(prof,z0,zs,xs,top):
        G=np.stack([np.stack([np.sin(a)*.0865*r*xs,np.full(49,y)+(top*np.cos(a) if y>.13 else 0*a),z0+np.cos(a)*.1015*r*zs],-1) for r,y in prof],1);m.grid(G,np.stack([np.repeat(a[:,None]*.2,len(prof),1),np.tile(np.linspace(0,.4,len(prof)),(49,1))],-1),blk,cu=True)
    shell([(1.0,.104),(1.02,.112),(1.02,.150),(1.0,.170),(.93,.186),(.75,.197),(.40,.203),(.01,.205)],-.004,1.0,1.0,.0)
    shell([(.90,.150),(.93,.19),(.93,.225),(.88,.252),(.72,.268),(.40,.277),(.01,.279)],-.034,.70,.98,-.004)
    m.tube(np.c_[np.sin(a)*.0885,np.full(49,.106),-.004+np.cos(a)*.1035],.0030,blk,6,cap=False)
    for sg in((1,-1) if wings else ()): # wings: broad ovals on short stems at the back
        th=np.linspace(0,2*PI,33);n=9;q=np.linspace(0,1,n);cx=.176;L,Hh=.098,.036
        for f in(1,-1):
            G=np.stack([np.stack([sg*(cx+np.cos(th)*L*r),.150+np.sin(th)*Hh*r*(1+.25*np.cos(th))+.012*(cx+np.cos(th)*L*r-.09)/.1,-.088-.018*((np.cos(th)*L*r+.1)/.2)**2+f*.0012+0*th],-1) for r in q],1);m.grid(G,np.stack([np.tile(q*.2,(33,1)),np.repeat(th[:,None]*.05,n,1)],-1),blk,cu=True,flip=(f*sg<0))
        m.tube(np.c_[sg*(cx+np.cos(th)*L),.150+np.sin(th)*Hh*(1+.25*np.cos(th))+.012*(cx+np.cos(th)*L-.09)/.1,-.088-.018*((np.cos(th)*L+.1)/.2)**2],.0026,blk,5,cap=False);m.tube([[sg*.055,.150,-.088],[sg*.09,.150,-.090]],.004,blk,6)
def kkal(m,ch): # runner's stiff black cap: a narrow funnel with its rim turned up
    a=np.linspace(0,2*PI,49);f_=(CLOTH,[.028,.026,.030])
    for pr,fl in(([(.0885,.098),(.0890,.120),(.0860,.165),(.0760,.215),(.0600,.265),(.0400,.315),(.0200,.355),(.0060,.378),(.0005,.381)],False),([(.0900,.098),(.0980,.104),(.1030,.132),(.1005,.158),(.0945,.150),(.0900,.128)],False)):
        G=np.stack([np.stack([np.sin(a)*r,np.full(49,y)+(.010*np.cos(a) if y<.2 else 0*a),np.cos(a)*r*(1.12 if y<.2 else 1.12-.12*(y-.2)/.18)-.006-.05*max(0,y-.2)],-1) for r,y in pr],1);m.grid(G,np.stack([np.repeat(a[:,None]*.2,len(pr),1),np.tile(np.linspace(0,.5,len(pr)),(49,1))],-1),f_,cu=True,flip=fl)
    for sg in(1,-1):m.tube([[sg*.083,.120,.012],[sg*.0835,.06,.016],[sg*.077,.0,.026],[sg*.058,ch[1]+.022,ch[2]-.030],[sg*.030,ch[1]-.006,ch[2]-.020],[sg*.004,ch[1]-.014,ch[2]-.014]],.0032,(CLOTH,[.03,.028,.03]),6,seg=.02)
def jeonrip(m,ch,full=True): # soldier's felt hat: round crown, flat brim, red tassel and a pheasant feather
    a=np.linspace(0,2*PI,61);f_=(CLOTH,[.030,.028,.030]);R=.215;q=np.linspace(0,1,6)
    for sg,dy in((1,0),(-1,-.006)):G=np.stack([np.stack([np.sin(a)*(.082+(R-.082)*f),np.full(61,.132+dy-.010*f**2),np.cos(a)*(.090+(R-.090)*f)-.006],-1) for f in q],1);m.grid(G,np.stack([np.repeat(a[:,None]*.3,6,1),np.tile(q*.3,(61,1))],-1),f_,cu=True,flip=sg<0)
    m.tube(np.c_[np.sin(a)*R,np.full(61,.119),np.cos(a)*R-.006],.0055,(CLOTH,[.05,.045,.045]),6,cap=False)
    pr=[(.0855,.132),(.087,.150),(.085,.185),(.078,.215),(.062,.240),(.036,.256),(.001,.261)];G=np.stack([np.stack([np.sin(a)*r,np.full(61,y),np.cos(a)*r*1.08-.006],-1) for r,y in pr],1);m.grid(G,np.stack([np.repeat(a[:,None]*.2,7,1),np.tile(np.linspace(0,.4,7),(61,1))],-1),f_,cu=True)
    m.tube(np.c_[np.sin(a)*.0880,np.full(61,.143),np.cos(a)*.0950-.006],.0050,(CLOTH,lin('#a8322a')),7,cap=False);m.lathe([(0,.026),(.010,.022),(.013,.010),(.009,0)],(BRZ,lin('#d8b060')),10,0,.258,-.006)
    for i in range(26 if full else 0): # tassel strands
        t=i/26*2*PI;l=.075+.02*math.sin(i*5);d=np.array([math.sin(t),0,math.cos(t)]);p=np.array([0,.276,-.006]);m.tube([p,p+d*.035+[0,.004,0],p+d*.075+[0,-.026,0],p+d*(.088+.008*math.sin(i*3))+[0,-.026-l,0]],[.0035,.0040,.0040,.0025],(CLOTH,lin('#b8302a')),5,cap=False)
    P=np.array([[.0,.272,-.01],[.015,.36,-.04],[.03,.43,-.10],[.04,.455,-.175]]);u=np.linspace(0,1,14);c=np.stack([np.interp(u,np.linspace(0,1,4),P[:,k]) for k in range(3)],1)
    for _ in range(3):c[1:-1]=(c[:-2]+2*c[1:-1]+c[2:])/4
    w=np.interp(u,[0,.15,.6,1],[.002,.010,.012,.003])
    if full:m.grid(np.stack([c+[-1,0,0]*w[:,None],c+[0,1,0]*(w[:,None]*.25),c+[1,0,0]*w[:,None]],1),np.stack([np.tile([0,.03,.06],(14,1)),np.repeat(u[:,None]*.5,3,1)],-1),(CLOTH,lin('#6a4a30')))
    for sg in(1,-1):m.tube([[sg*.083,.130,.012],[sg*.0835,.06,.016],[sg*.077,.0,.026],[sg*.058,ch[1]+.022,ch[2]-.030],[sg*.030,ch[1]-.006,ch[2]-.020],[sg*.004,ch[1]-.014,ch[2]-.014]],.0045,(GLZ,lin('#c08a3a')) if full else (CLOTH,lin('#3a3834')),6,seg=.02)
def spear(m,o,d): # three-pointed spear, butt on the ground
    x,z=o[0],o[2];m.tube([[x+.004,.0,z+.032],[x,1.2,z+.032],[x-.004,2.28,z+.032]],[.0155,.0165,.014],(WOODL,lin('#7c2a1c')),9,seg=.12);m.lathe([(.016,.05),(.021,.045),(.019,0),(0,-.0)],(BRZ,lin('#8a8478')),9,x+.004,0,z+.032);y=2.26;c=(BRZ,lin('#c8ccd0'))
    m.push(x-.004,y,z+.032);m.lathe([(.017,-.05),(.022,-.04),(.022,.04),(.012,.07)],c,9)
    def bl(L,w):return [(-w,0),(w,0),(w*1.15,L*.55),(0,L),(-w*1.15,L*.55)]
    m.poly(bl(.34,.017),.010,c,.004);m.poly([(-.10,.02),(.10,.02),(.10,.045),(-.10,.045)],.012,c,.003)
    for sg in(1,-1):m.push(sg*.095,.03,0);m.poly(bl(.21,.012),.009,c,.003);m.pop()
    for i in range(18):t=i/18*2*PI;q=np.array([math.sin(t),0,math.cos(t)]);m.tube([q*.018+[0,-.05,0],q*.036+[0,-.075,0],q*.034+[0,-.20-.02*math.sin(i*4),0]],[.004,.005,.003],(CLOTH,lin('#b8302a')),5,cap=False)
    m.pop()
def kasaya(s,sp,g,k,col): # shoulder robe: a second layer cut from the cloth of the robe itself, over the left shoulder and under the right arm, with a stitched border and a ring
    s.parts=[q for q in s.parts if q['n'] not in('tie1','tie2','bow','knot','bind')]
    v,t=g['v'],g['t'];J=s.J;ny=J[3][1];lo=v[:,1].min();V,t2,uv,ch=charts(s);p=v[V];x,y=p[:,0],p[:,1];yb=lo+(.17 if sp['mo']!='sit' else .05)*k
    top=np.where(x<.03*k,(ny-.045*k)+(x-.055*k)*1.32,9.) # rises from under the right arm to the left side of the neck
    f=np.minimum(top-y,y-yb-.05*k*np.sin(x*3)) if sp['mo']!='sit' else top-y
    R_=v[v[:,0]<-.1*k];Y_=np.arange(lo+.3*k,ny,.012);M_=[] # the right sleeve stays bare: the middle of the gap between sleeve and body, level by level
    for h_ in Y_:q=np.sort(-R_[np.abs(R_[:,1]-h_)<.011][:,0]);d_=np.diff(q) if len(q)>1 else np.zeros(1);i=int(np.argmax(d_));M_.append((q[i]+q[i+1])/2 if d_[i]>.026*k else np.nan)
    M_=np.array(M_);o_=~np.isnan(M_)
    if sp['mo']!='sit' and o_.any():
        h1=Y_[o_].max();h0=Y_[o_].min();m_=np.interp(y,Y_[o_],M_[o_]);f=np.where((x<0)&(y>h0-.02),np.minimum(f,m_+x),f);f=np.where((x<-.13*k)&(y>h1),np.minimum(f,h1-y+.02),f)
    else:f=np.where(ch==2,-.02,f)
    L=np.where(ch==1,(.34*k-np.abs(x-J[BONES.index('armL')][0]))*1.,9.);f=np.minimum(f,L);D=np.stack([s.g['top']['an'][i][V] for i in range(s.N)],1).reshape(len(V),-1);N_=np.stack([nrm(s.g['top']['an'][i],t)[V] for i in range(s.N)],1).reshape(len(V),-1)
    A=np.c_[D,N_,uv,f,p];K=s.N*3
    def clipn(A,t,f):
        q=f>0;n=q[t].sum(1);T=[t[n==3]];E={};W=list(A)
        def cut(a,b):
            e=(min(a,b),max(a,b))
            if e not in E:r=f[a]/(f[a]-f[b]);E[e]=len(W);W.append(A[a]+(A[b]-A[a])*r)
            return E[e]
        for tr in t[(n==1)|(n==2)]:
            r=q[tr]
            if r.sum()==1:i=int(np.argmax(r));a,b,c=tr[i],tr[(i+1)%3],tr[(i+2)%3];T.append([[a,cut(a,b),cut(a,c)]])
            else:i=int(np.argmin(r));a,b,c=tr[i],tr[(i+1)%3],tr[(i+2)%3];X,Y=cut(a,b),cut(a,c);T.append([[X,b,c],[X,c,Y]])
        T=np.concatenate(T).astype(int);u,i=np.unique(T,return_inverse=True);return np.array(W)[u],i.reshape(-1,3)
    A,t3=clipn(A,t2,f);ff=A[:,2*K+2];pos=A[:,:K].reshape(-1,s.N,3);nn=A[:,K:2*K].reshape(-1,s.N,3);nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-9;lift=(.015 if sp['mo']=='sit' else .006)+.005*np.minimum(1,ff/.02);an=(pos+nn*lift[:,None,None]).transpose(1,0,2)
    _,wd=np.unique(np.round(A[:,-3:],5),axis=0,return_inverse=True);c0=col(sp['kasaya']);bd=np.clip(1-np.abs(ff-.020)/.004,0,1);pan=np.abs((A[:,2*K]*.45/.17+.5)%1-.5)<.02;s.add('kasaya',an,t3,A[:,2*K:2*K+2],c0,CLOTH,w=wd.ravel());q=s.parts[-1]['c'];q[:,:3]*=(1-.35*bd)[:,None]
    e=np.linspace(0,1,40);X=.045*k-(.235*k)*e;s.ribbon('top',s.front('top',X,(ny-.045*k)+(X-.055*k)*1.32),[(-.016,.008),(-.015,.0165),(0,.0185),(.015,.0165),(.016,.008)],c0*.80,name='kaborder')
    a=np.linspace(0,2*PI,26);c=np.array([.035*k,ny-.115*k]);s.ribbon('top',s.front('top',c[0]+np.sin(a)*.021*k,c[1]+np.cos(a)*.021*k),[(-.0045,.019),(-.003,.024),(0,.0255),(.003,.024),(.0045,.019)],'#d8c89a',lay=GLZ,n=26,name='ring')
def sash(s,sp,g,k,col): # broad cloth belt with two hanging ends
    yb=s.P.get('belty',s.J[7][1]-.235*k);v=g['v'];a=np.linspace(0,2*PI,64);m=(np.abs(v[:,1]-yb)<.03)&(np.abs(v[:,0])<.30*k);th=np.arctan2(v[m][:,0],v[m][:,2]-g['cz']);r=np.hypot(v[m][:,0],v[m][:,2]-g['cz']);rr=np.array([np.median(r[np.abs((th-q+PI)%(2*PI)-PI)<.16]) if (np.abs((th-q+PI)%(2*PI)-PI)<.16).any() else .16 for q in a]);rr=np.minimum(rr,.21*k);p=np.c_[np.sin(a)*rr,np.full(64,yb),g['cz']+np.cos(a)*rr]
    s.ribbon('top',p,[(-.036,.0),(-.034,.010),(-.012,.013),(.012,.013),(.034,.010),(.036,.0)],sp['belt'],n=80,name='sash');s.ribbon('top',p+[0,.012,0],[(-.004,.013),(0,.017),(.004,.013)],col(sp['belt'])*.7,n=80,name='sash2')
    x0=.035;s.ribbon('top',s.front('top',np.linspace(x0-.03,x0+.03,5),np.full(5,yb)),[(-.034,.010),(-.02,.030),(.02,.030),(.034,.010)],sp['belt'],n=7,name='knot')
    for dx,L in((-.012,.44),(.040,.50)):yy=np.linspace(yb-.01,yb-L*k,30);s.ribbon('top',s.front('top',x0+dx+.012*np.sin(np.linspace(0,3,30)),yy),[(-.030,.003),(-.028,.010),(0,.013),(.028,.010),(.030,.003)],sp['belt'],lift=.004,name='sashend')
def official(s,sp,g,k,col): # side tie, rank badges on chest and back, stiff belt standing off the robe
    J=s.J;sh=J[7][1]
    if sp.get('badge'):
        n=15;c=.122*k;y0=sh-.150*k;u=np.linspace(-1,1,n)
        for sg in(1,-1):
            X,Y=np.meshgrid(u*c,y0+u*c,indexing='ij');p=s.front('top',X.ravel(),Y.ravel(),sg)
            q=p[:,2].reshape(n,n)
            q0=q*sg;q=q0.copy()
            for _ in range(12):e=np.pad(q,1,mode='edge');q=np.maximum(q0,(q*2+e[:-2,1:-1]+e[2:,1:-1]+e[1:-1,:-2]+e[1:-1,2:])/6)
            p[:,2]=sg*(q.ravel()+.010);i=np.arange((n-1)*n).reshape(n-1,n)[:,:-1].ravel();t=np.r_[np.c_[i,i+n,i+n+1],np.c_[i,i+n+1,i+1]];t=t if sg>0 else t[:,::-1];U=np.c_[(np.repeat(u,n)*sg+1)/2,1-(np.tile(u,n)+1)/2]
            s.add('badge',s.bind('top',p),t,U,(1,1,1),70)
    if sp.get('hoop'):
        yb=sh-.385*k;v=g['v'];a=np.linspace(0,2*PI,73);m=(np.abs(v[:,1]-yb)<.03)&(np.abs(v[:,0])<.26*k);rx=np.quantile(np.abs(v[m][:,0]),.97);zz=v[m][:,2];z1,z0=np.quantile(zz,.995),np.quantile(zz,.005);cz=(z1+z0)/2;rz=(z1-z0)/2;rx=min(rx,.178*k)
        P=lambda e,dy:np.c_[np.sin(a)*(rx+e),yb+dy+.012*np.cos(a),cz+np.cos(a)*(rz+e)];n=73
        ring=[P(.016,-.016),P(.022,-.017),P(.022,.017),P(.016,.016)];V=np.stack(ring,1).reshape(-1,3);K=4;i,j=np.meshgrid(np.arange(n-1),np.arange(K),indexing='ij');A=(i*K+j).ravel();B=(i*K+(j+1)%K).ravel();t=np.r_[np.c_[A,A+K,B+K],np.c_[A,B+K,B]];nn=nrm(V,t);cc=np.repeat(P(0,0)*[0,1,0]+[0,0,cz],K,0)
        if np.einsum('ij,ij->i',nn[1::4],(V-cc)[1::4]).sum()<0:t=t[:,::-1]
        bd=s.bind('top',V);bd=np.repeat(bd.mean(1,keepdims=True)-V.mean(0),len(V),1)*[1,1,1]+V # moves as one stiff ring with the chest
        s.add('hoop',bd,t,np.c_[V[:,0]+V[:,2],V[:,1]]/.45,(.022,.018,.018),GLZ)
        for i in range(0,72,6): # plaques
            if i in(33,39):continue
            q=[P(.0245,-.013)[i-2],P(.0245,-.013)[i+2],P(.0245,.013)[i+2],P(.0245,.013)[i-2]];o=np.array([math.sin(a[i]),0,math.cos(a[i])]);q=np.array(q)
            t=np.array([[0,1,2],[0,2,3]]);f=np.cross(q[1]-q[0],q[2]-q[0])@o;t=t if f>0 else t[:,::-1];s.add('plaq',bd.mean(1,keepdims=True)-V.mean(0)+q,t,np.zeros((4,2)),lin('#d9b05a'),BRZ)
def P_top(s):return s.J[7][1]-.13*s.k
def finish(s,nm):
    P=s.parts;an=np.concatenate([p['an'] for p in P],1);off=np.cumsum([0]+[p['an'].shape[1] for p in P]);t=np.concatenate([p['t']+o for p,o in zip(P,off)]).astype(int);uv=np.concatenate([p['uv'] for p in P]);c=np.concatenate([p['c'] for p in P]);w=np.concatenate([p['w']+o for p,o in zip(P,off)]);a=t[:,0];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];N=len(an)
    # sky seen by every vertex, averaged over two moments of the loop; hair and hat cards count half
    rg=np.random.default_rng(1);sky=np.zeros(an.shape[1])
    lay=c[:,3];solid=~np.isin(lay[t[:,0]],[50,51])
    for f in(0,N//2):
        x=an[f];n=nrm2(x,t,w);sc=rs.EmbreeScene();mc.TriangleMesh(sc,x[t[solid]].astype(np.float32));gy=-.0;R=40;acc=np.zeros(len(x));wt=np.zeros(len(x))
        for r in range(R):
            u=(r+rg.random(len(x)))/R;ph=rg.random(len(x))*2*PI;zz=np.sqrt(1-u);d=np.c_[np.sqrt(u)*np.cos(ph),np.sqrt(u)*np.sin(ph),zz];b1=np.cross(n,np.where(np.abs(n[:,:1])>.6,[[0,1.,0]],[[1.,0,0]]));b1/=np.linalg.norm(b1,axis=1,keepdims=True)+1e-9;b2=np.cross(n,b1);D=b1*d[:,:1]+b2*d[:,1:2]+n*d[:,2:];h=sc.run((x+n*.003).astype(np.float32),D.astype(np.float32),output=1);free=(h['primID']<0)|(h['tfar']>1.2);lum=np.where(D[:,1]>0,1.,.28);acc+=free*lum
        sky+=acc/R/2
    # movement: mean + a few weighted shifts
    X=an.reshape(N,-1);mu=X.mean(0);Y=X-mu;K_=np.linalg.eigh(Y@Y.T);o=np.argsort(-K_[0]);U=K_[1][:,o];Wt=[];Bs=[]
    for k in range(1,N):
        if k>16:break
        u=U[:,:k];B=u.T@Y;er=np.quantile(np.abs(Y-u@B),.9995)
        if er<.0035 and k>=2 or k==14:break
    sc_=np.abs(B).max(1);Wt=u*sc_[None]*1.;B=B/1.;B=B/sc_[:,None] # weights carry the size, shapes are within +-1
    amp=np.abs(Wt).max(0);
    st=float(s.P.get('stride',0))
    r=dict(nm=nm,mu=mu.reshape(-1,3),B=B.reshape(k,-1,3),W=Wt,t=t,uv=uv,c=c,w=w,sky=np.clip(sky/.95,0,1),stride=st,eye=float(s.J[4][1]),h=float(an[...,1].max()),N=N,mo=s.sp['mo']);pickle.dump(r,open(OUT+nm+'_fin.pkl','wb'));print(nm,'verts',an.shape[1],'tris',len(t),'shapes',k,'err mm %.1f'%(er*1e3),'stride %.2f'%st);return r
def nrm2(x,t,w):
    n=np.zeros_like(x);f=np.cross(x[t[:,1]]-x[t[:,0]],x[t[:,2]]-x[t[:,0]])
    for i in range(3):np.add.at(n,w[t[:,i]],f)
    n=n[w];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
if __name__=='__main__':
    for nm in sys.argv[1:]:t0=time.time();finish(build(nm),nm);print('%.0fs'%(time.time()-t0))
