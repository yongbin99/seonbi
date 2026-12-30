# costumes: which garments, in which pose
from heads import *
T0,T1,T2,T3='top','bot','acc','fix'
def col_pts(x,J,ex=None,sit=0,leg=None,k=1):
    """collision samples of the body (optionally with trousers already on)"""
    b=x[:13380];t=tris(BF);n=normals(b,t);u=np.unique(BF);P=[b[u]];N=[n[u]];f=b[BF].mean(1);fn=n[BF].mean(1);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9;P.append(f);N.append(fn)
    for v,t in ex or []:P.append(v);N.append(normals(v,t))
    return np.concatenate(P),np.concatenate(N)
SLOT={'top':1,'bot':2,'acc':3,'fix':0}
SLV={'narrow':([0,.25,.6,.9,1],[0,.012,.030,.030,.028],[.02,.022,.022,.020,.018]),'mid':([0,.25,.6,.9,1],[0,.03,.075,.10,.10],[.022,.024,.024,.022,.02]),'wide':([0,.25,.6,.9,1],[0,.05,.17,.27,.28],[.024,.026,.028,.026,.024]),'fem':([0,.25,.6,.9,1],[0,.012,.034,.030,.018],[.014,.014,.014,.012,.008])}
def make(o):
    """o: body, arm, sit, kind, sleeve, robe hem height, collar, belt, badge ... -> Mesh, joints"""
    sx=o['body'];v=make_body(sx);sit=o.get('sit',0);fem=sx=='F' or o.get('fem',0);x,J,G=bind(v,o.get('arm','down'),sit,fem);k=HT[sx]/1.64;M=Mesh();b=x[:13380];w=W21[:13380]
    hip=J[13][1];kne=J[15][1];ny=J[3][1];sh=J[7][1]
    # hands (and whatever skin the clothes leave bare)
    hq=facesel((w[:,11]+w[:,12]>.25)|((w[:,9:13].sum(1)>.9)&(w[:,11]+w[:,12]>.02)));q,u=compact(hq);fu=None
    def skinpart(mask):
        m=mask[BF].all(1);q=BF[m];kk={};vi=[];ui=[];Q=np.zeros_like(q);uq=FU[np.array([i for i,f in enumerate(FV) if (f<13380).all()])][m]
        for r in range(len(q)):
            for c in range(4):
                z=(q[r,c],uq[r,c])
                if z not in kk:kk[z]=len(vi);vi.append(z[0]);ui.append(z[1])
                Q[r,c]=kk[z]
        vi=np.array(vi);t=tris(Q);uv=UV[ui].copy();uv[:,1]=1-uv[:,1];W=w[vi].copy();nn=normals(b,tris(BF))[vi];M.add(b[vi],t,uv,(1,1,1),'bf' if sx!='M' else 'bm',9,W,n=nn,aoc=ao(b,tris(BF),4,.6)[vi])
    def nkpart(): # the neck faces the head scan does not cover
        fi=np.array([i for i,f in enumerate(FV) if (f<13380).all()]);c=UV[FU[fi]].mean(1);isl=(c[:,0]>.635)&(1-c[:,1]>.175)&(1-c[:,1]<.86);hw=(w[:,3]+w[:,4]);m=((hw>.05)&(b[:,1]>ny-.06*k)&(b[:,1]<ny+.13*k))[BF].all(1)&~(isl&((hw>.12)&(b[:,1]>ny-.045))[BF].all(1));q=BF[m];uq=FU[fi][m];vi=q.ravel();t=tris(np.arange(len(vi)).reshape(-1,4));uv=UV[uq.ravel()].copy();uv[:,1]=1-uv[:,1];M.add(b[vi],t,uv,(1,1,1),'bf' if sx!='M' else 'bm',9,w[vi].copy(),n=normals(b,tris(BF))[vi],aoc=ao(b,tris(BF),4,.6)[vi])
    hm=(w[:,11]+w[:,12]>.25)|((w[:,9:13].sum(1)>.8)&(w[:,11]+w[:,12]>.004))
    if o.get('bare'):hm=hm|((w[:,[1,2,3,5,6,7,8,9,10]].sum(1)>.4)&(b[:,1]<ny+.05)&(b[:,1]>hip+.02))|((w[:,15:21].sum(1)>.5))
    if o.get('barefoot'):hm=hm|(w[:,17:21].sum(1)>.2)|((w[:,15:17].sum(1)>.5)&(b[:,1]<J[17][1]+.16*k))
    hm=hm|((b[:,1]>ny-.17*k)&(b[:,2]>J[3][2]-.02)&(np.abs(b[:,0])<.085*k)&(w[:,[2,3,5,6]].sum(1)>.6)&(b[:,1]<ny+.09*k));skinpart(hm);nkpart();col=col_pts(x,J);S=[];thin=.0055
    fl=.012 if sit else -1
    # ---- trousers
    pt=None
    if not fem or o.get('kid'):
        rb='robe' in o;e=([.03,.045,.040,.010,.005] if not rb else [.026,.034,.03,.014,.004]);top=hip+.13*k
        if o.get('bare'):e=[.035,.05,.03,.02,.02]
        P=pants(x,J,dict(top=top,ease=[q*k for q in e],col=col,steps=110 if rb else 170,scale=1.0 if rb else 1.07,floor=fl,sit=sit));pt=P
        c=o.get('botcol');M.add(P[0],P[1],P[2],c or (1,1,1),'cloth',0 if c else SLOT[o.get('botslot','top')],P[3],aoc=ao(P[0],P[1]))
        if not sit and not o.get('bare'):  # gaiters tied under the knee
            if o.get('gaiter',1) and not rb:
                m=w[:,15:17].sum(1)>.6;y0,y1=J[17][1]+.045*k,J[15][1]-.10*k;q=facesel(m&(b[:,1]>y0)&(b[:,1]<y1));q,u=compact(q);n=normals(b,tris(BF))[u];vv,q,(wv,nn)=subdiv(b[u],q,(w[u],n));t=tris(q);vv=smooth(vv,t,4)+nn*.017*k;
                for s,kk in((1,15),(-1,16)):
                    for yy in(y1-.012,y0+.012):
                        r=np.abs(vv[:,1]-yy)<.02;r&=(vv[:,0]*s>0);r2=(np.abs(P[0][:,1]-yy)<.02)&(P[0][:,0]*s>0);p=P[0][r2] if r2.sum()>8 else vv[r];c0=p.mean(0);R=np.hypot(p[:,0]-c0[0],p[:,2]-c0[2]);R=np.quantile(R,.7)+.003;a=np.linspace(0,2*PI,13);vt,tt,uu=tube(np.c_[c0[0]+np.cos(a)*R,np.full(13,yy),c0[2]+np.sin(a)*R],.0045,5);M.add(vt,tt,uu,o.get('tie',(.80,.76,.66)),'cloth',0,bone=BONES[kk])
        elif not sit and not rb:pass
    if not o.get('barefoot') and not o.get('bare'):feet(M,x,J,None if sit else o.get('shoe',((.72,.60,.36),'straw')),bare=0,fem=fem)
    if o.get('bare'):
        feet(M,x,J,None,bare=1) if 0 else None;return M,J,x,Surf([(M.p[0]['v'],M.p[0]['t'],M.p[0]['W'])]),pt
    # ---- lower tube
    if fem and not o.get('kid'):
        top=o.get('ctop',sh-.145*k);L=top-(.035 if not sit else .0)
        pc=(b*0+0);# petticoat shape
        a=np.linspace(0,2*PI,40,endpoint=False)
        if not sit:
            pr=[(top,.128),(top-.12,.150),(hip+.08,.205),(hip-.10,.235),(kne,.262),(.03,.285)];yy=np.linspace(top,.03,26);rr=np.interp(-yy,[-q[0] for q in pr],[q[1]*k for q in pr]);cz=ringr(b,w,J,hip,24,0)[0][1]*.6
            pp=np.array([[r*math.sin(q)*1.0,y,cz+r*math.cos(q)*.9] for y,r in zip(yy,rr) for q in a]);pn=np.array([[math.sin(q),.15,math.cos(q)] for y in yy for q in a]);pn/=np.linalg.norm(pn,axis=1,keepdims=True);cc=(np.r_[col[0][col[0][:,1]>hip],pp],np.r_[col[1][col[0][:,1]>hip],pn])
            C_=[(0,.95*k),(.10,1.7*k),(.5,2.5*k),(1,2.95*k)]
            s=skirt(x,J,dict(top=top,len=L,N=150,M=30,circ=C_,col=cc,fold=.035*k,open=.62,off=.014,kmax=24,bone=2,steps=200,bend=.06,thick=.004))
        else:
            s=skirt(x,J,dict(top=top,len=1.02*k*1.0,N=150,M=30,circ=[(0,.95*k),(.10,1.8*k),(.4,3.0*k),(1,3.6*k)],col=col,fold=.05,flat=1,off=.014,kmax=20,bone=2,floor=.008,sit=1,steps=300,bend=.05,thick=.014))
        c=o.get('botcol');M.add(s[0],s[1],s[2],c or (1,1,1),'cloth',0 if c else 2,s[3],aoc=ao(s[0],s[1],7,1.3),two=0);sk=s
        if o.get('apron') and not sit:
            f=Surf([(s[0],s[1],s[3])]);nu,nv=14,18;V=[];Wt=[]
            for j in range(nv):
                for i in range(nu):
                    f_=j/(nv-1);y=top-.03-f_*(L*.62);xx=(i/(nu-1)-.5)*(.17+.20*f_)*k*1.05;p,n,ww=f.front(xx,y,1,14);V.append(p+n*.024);Wt.append(ww)
            V=np.array(V);t=np.array([z for j in range(nv-1) for i in range(nu-1) for z in((j*nu+i,(j+1)*nu+i,(j+1)*nu+i+1),(j*nu+i,(j+1)*nu+i+1,j*nu+i+1))]);V=smooth(V,t,2);n=normals(V,t);M.add(V,t if n[:,2].sum()>0 else t[:,::-1],V[:,:2],(.90,.87,.80),'cloth',0,np.array(Wt),aoc=ao(V,t))
    elif 'robe' in o:
        top=sh-.10*k;ex=[(pt[0],pt[1])];cc=col_pts(x,J,ex);h=o['robe']*k;L=top-h;full=o.get('full',1)
        if not sit:s=skirt(x,J,dict(top=top,len=L,N=112,M=30,circ=[(0,.92*k),(.12,1.12*k*(.5+.5*full)),(.45,1.5*k*full),(1,2.05*k*full)],col=cc,fold=.035*k,open=.80,off=.020,kmax=12,steps=210,thick=.012,bend=.14))
        else:s=skirt(x,J,dict(top=top,len=.98*k,N=120,M=30,circ=[(0,.92*k),(.12,1.12*k),(.4,1.9*k),(1,2.7*k)],col=cc,fold=.045,flat=1,off=.020,kmax=14,floor=.008,sit=1,steps=300,thick=.014,bend=.10))
        c=o.get('topcol');M.add(s[0],s[1],s[2],c or (1,1,1),'cloth',0 if c else 1,s[3],aoc=ao(s[0],s[1],7,1.3));sk=s
    else:sk=None
    # ---- upper
    sx_,sw,se=SLV[o.get('sleeve','narrow')];sw=[q*k for q in sw];se=[q*k for q in se]
    hem=(hip+.015*k if not fem else sh-.175*k) if 'robe' not in o else sh-.172*k
    if o.get('kid'):hem=hip+.03*k if not fem else sh-.14*k
    if o.get('long'):hem=hip-.10*k
    ex=[(pt[0],pt[1])] if pt is not None and 'robe' not in o else []
    if sk is not None:m=sk[0][:,1]>sh-.36*k;ex+=[(sk[0],sk[1])]
    U=upper(x,J,G,dict(hem=hem,ease=(.024 if not fem else .013)*k,sx=sx_,sw=sw,se=se,col=col_pts(x,J,ex) if not fem else col_pts(x,J,ex),flare=.22 if 'robe' not in o and not fem else 0,pin='robe' in o,steps=170,scale=1.03,thick=thin))
    c=o.get('topcol');uo=U[0];ua=ao(uo,U[1],6,1.2);sc=o.get('slvcol');cc_=np.broadcast_to(np.array(c or (1,1,1.)),(len(uo),3)).copy();aoff=U[5]
    cs=np.ones(len(uo))
    if sc:cc_[~aoff]=sc
    if o.get('cuff'):cc_[U[4]>o.get('cuffat',.90)]=o['cuff']
    M.add(uo,U[1],U[2],cc_,'cloth',0 if c else 1,U[3],aoc=ua);
    parts=[(uo,U[1],U[3])]
    if sk is not None:parts.append((sk[0],sk[1],sk[3]))
    Sf=Surf(parts)
    # ---- waistcoat / sleeveless coat (jeonbok) in the accent colour
    if o.get('vest'):
        off=aoff&(U[3][:,7:11].sum(1)<.35);q=U[1][off[U[1]].all(1)];q,u=compact(q);vv=smooth(uo,U[1],3)[u];n=normals(uo,U[1])[u];vv=vv+n*.009;M.add(vv,q,U[2][u],o.get('vestcol',(1,1,1)),'cloth',0 if o.get('vestcol') else 3,U[3][u],aoc=ao(vv,q)*ua[u]);parts.append((vv,q,U[3][u]))
        if sk is not None and o['vest']==2:
            vv=smooth(sk[0],sk[1],2);n=normals(sk[0],sk[1]);vv=vv+n*.010;keep=(vv[:,1]>o['robe']*k+.10)&~((np.abs(vv[:,0])<.02*k)&(vv[:,2]>0)&(vv[:,1]<sh-.42*k));q=sk[1][keep[sk[1]].all(1)];q,u=compact(q);M.add(vv[u],q,sk[2][u],o.get('vestcol',(1,1,1)),'cloth',0 if o.get('vestcol') else 3,sk[3][u],aoc=ao(sk[0],sk[1])[u],two=0);parts.append((vv[u],q,sk[3][u]))
        Sf=Surf(parts)
    # ---- collar, white edging, ties
    K=k;bc=o.get('collar');mainc=o.get('topcol') or (1,1,1);ms=0 if o.get('topcol') else 1;zz=ny+.012*K
    wl=.070*K if not fem else .060*K
    lo=o.get('vdrop',.30 if not fem else .165)*K;xs=.105*K if not fem else .055*K
    if o.get('round'):  # official's round collar
        a=np.linspace(-PI,PI,41);rr=[];
        for q in a:
            dirn=np.array([math.sin(q),math.cos(q)]);rr.append([dirn[0]*.082*K,ny+.004*K-.040*K*math.cos(q),J[3][2]-.004+dirn[1]*.080*K+.018*K*max(0,math.cos(q))])
        v_,t_,u_=tube(np.array(rr),.011*K,7);M.add(v_,t_,u_,mainc,'cloth',ms,bone='chest',aoc=np.full(len(v_),.85));v_,t_,u_=tube(np.array(rr)*[.93,1,.95]+[0,.010,0],.007*K,6);M.add(v_,t_,u_,(.95,.94,.90),'cloth',0,bone='chest')
    else:
        band=bc or tuple(np.array(mainc)*(.93))
        strip(M,Sf,[(-wl*.86,zz),(-.030*K,ny-.075*K),(.014*K,ny-lo*.72)],.036*K,band,'cloth',0 if bc else ms,.006,n=12)
        strip(M,Sf,[(-wl*.80,zz+.004),(-.022*K,ny-.066*K),(.014*K,ny-lo*.56)],.013*K,(.97,.96,.92),'cloth',0,.0085,n=11)
        strip(M,Sf,[(wl*.86,zz),(.034*K,ny-.072*K),(-.020*K,ny-lo*.62),(-xs,ny-lo)],.040*K,band,'cloth',0 if bc else ms,.010,n=16)
        strip(M,Sf,[(wl*.78,zz+.004),(.022*K,ny-.066*K),(-.030*K,ny-lo*.58),(-xs*.80,ny-lo*.80)],.013*K,(.97,.96,.92),'cloth',0,.0135,n=14)
        # back of the collar
        a=np.linspace(PI*.32,PI*1.68,25);V=[];ee=np.sort(np.r_[U[1][:,[0,1]],U[1][:,[1,2]],U[1][:,[2,0]]],1);uq_,ct=np.unique(ee,axis=0,return_counts=True);bd=np.unique(uq_[ct==1]);bd=bd[(uo[bd,1]>ny-.10*K)&(np.abs(uo[bd,0])<.16*K)&(aoff[bd])];ba=np.arctan2(uo[bd,0],uo[bd,2]-J[3][2]);br=np.hypot(uo[bd,0],uo[bd,2]-J[3][2]);oi=np.argsort(ba);ba,br,by=ba[oi],br[oi],uo[bd[oi],1];ba=np.r_[ba-2*PI,ba,ba+2*PI];br=np.tile(br,3);by=np.tile(by,3)
        for q in a:
            d=np.array([math.sin(q),0,math.cos(q)]);wt=np.exp(-((ba-q)/.12)**2);wt=wt if wt.sum()>1e-6 else np.exp(-((ba-q)/.5)**2);R0=(br*wt).sum()/wt.sum()+.014*K;y=(by*wt).sum()/wt.sum();lo_=np.array([d[0]*R0,y+.002,J[3][2]+d[2]*R0]);R0=R0-.012*K*max(0,abs(q-PI)-1.2)/.9;rh=min(R0-.012,.066*K);hi=np.array([d[0]*rh,max(y+.012,ny+(.022-.012*max(0,math.cos(q)))*K),J[3][2]-.006+d[2]*rh]);V+=[lo_,hi]
        V=np.array(V);t=np.array([z for i in range(24) for z in((2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2))]);M.add(V,t,np.c_[V[:,0],V[:,1]],band,'cloth',0 if bc else ms,bone='chest',two=1,keep=1)
        V2=V.copy();c_=np.array([0,0,J[3][2]]);V2[::2]=V[1::2]*.62+V[::2]*.38;V2+=((V2-c_)*[1,0,1])*.02+[0,.0025,0];M.add(V2,t,np.c_[V[:,0],V[:,1]],(.97,.96,.92),'cloth',0,bone='chest',two=1,keep=1)
    gc=o.get('gcolr');gs=0 if gc else ms;gc=gc or tuple(np.array(mainc)*.97)
    if o.get('ties',1) and not o.get('round'):
        kx,ky=(-xs*.72,ny-lo*.93);w_=.024*K if not fem else .019*K;L1=(.30 if not fem else .24)*K
        for dx,l_,s_ in((.022,L1,0),(-.016,L1*.86,1)):strip(M,Sf,[(kx,ky),(kx+dx*.6*K,ky-l_*.45),(kx+dx*K,ky-l_)],w_,gc,'cloth',gs,.013+.002*s_,n=12)
        strip(M,Sf,[(kx-.004*K,ky+.004*K),(kx+.055*K,ky-.012*K),(kx+.085*K,ky-.045*K)],w_*1.1,gc,'cloth',gs,.017,n=8,taper=.7);strip(M,Sf,[(kx-.010*K,ky+.010*K),(kx+.012*K,ky-.012*K)],w_*1.25,gc,'cloth',gs,.021,n=5)
    # front edge of the robe
    if 'robe' in o and not o.get('round'):
        bx=-.075*K;strip(M,Sf,[(bx,ny-lo),(bx-.01,(ny-lo+o['robe']*K)/2 if not sit else ny-lo-.12),(bx-.015,o['robe']*K+.03 if not sit else ny-lo-.22)],.010*K,tuple(np.array(mainc)*.90),'cloth',ms,.003,n=26 if not sit else 8)
    # ---- belts
    bl=o.get('belt')
    if bl:
        kind,bcx=bl;y=sh-.150*K if kind=='cord' else sh-.215*K if kind=='sash' else sh-.20*K;vv=np.concatenate([p[0][np.abs(p[0][:,1]-y)<.03] for p in parts]);ww=np.concatenate([p[2][np.abs(p[0][:,1]-y)<.03] for p in parts]);m=(ww[:,7:13].sum(1)<.35);vv=vv[m];cz=(vv[:,2].max()+vv[:,2].min())/2;a=np.arctan2(vv[:,0],vv[:,2]-cz);r=np.hypot(vv[:,0],vv[:,2]-cz);th=np.linspace(-PI,PI,49);R=np.array([np.quantile(r[np.abs((a-q+PI)%(2*PI)-PI)<.22],.8) if (np.abs((a-q+PI)%(2*PI)-PI)<.22).any() else r.mean() for q in th])
        for _ in range(3):R=(np.roll(R[:-1],1)+2*R[:-1]+np.roll(R[:-1],-1))/4;R=np.r_[R,R[0]]
        if kind=='cord':
            for dy in(.004,-.004):v_,t_,u_=tube(np.c_[np.sin(th)*(R+.003),y+dy+.004*np.cos(th),cz+np.cos(th)*(R+.003)],.0042,6);M.add(v_,t_,u_,(1,1,1),'cloth',3,bone='chest')
            for dx,l_ in((.030,.42),(.052,.38)):
                strip(M,Sf,[(dx,y),(dx+.004,y-l_*K*.6),(dx+.008,y-l_*K)] if not sit else [(dx,y),(dx,y-.13)],.006,(1,1,1),'cloth',3,.010,n=14);
                if not sit:strip(M,Sf,[(dx+.008,y-l_*K),(dx+.010,y-l_*K-.09)],.017,(1,1,1),'cloth',3,.014,n=5)
        elif kind=='sash':
            V=[];
            for q,r_ in zip(th,R):
                for h_,f in((-.03,.004),(-.022,.011),(0,.013),(.022,.011),(.03,.004)):V.append([math.sin(q)*(r_+f),y+h_*K,cz+math.cos(q)*(r_+f)])
            V=np.array(V);t=np.array([z for i in range(48) for j in range(4) for z in((i*5+j,(i+1)*5+j,(i+1)*5+j+1),(i*5+j,(i+1)*5+j+1,i*5+j+1))]);n=normals(V,t);t=t if (n*(V-[0,y,cz])).sum()>0 else t[:,::-1];M.add(V,t,np.c_[np.repeat(th*.17,5),V[:,1]],(1,1,1),'cloth',3,bone='chest');strip(M,Sf,[(.03,y-.02),(.036,y-.22*K)] if not sit else [(.03,y-.02),(.03,y-.1)],.038*K,(1,1,1),'cloth',3,.016,n=9)
        else: # stiff court belt standing off the body
            V=[];
            for q,r_ in zip(th,R):
                rr=max(r_+.012,.17*K)
                for h_,f in((-.017,0),(-.017,.007),(.017,.007),(.017,0)):V.append([math.sin(q)*(rr+f)*1.04,y+h_*K+.006,cz+math.cos(q)*(rr+f)])
            V=np.array(V);t=np.array([z for i in range(48) for j in range(4) for z in((i*4+j,(i+1)*4+j,(i+1)*4+(j+1)%4),(i*4+j,(i+1)*4+(j+1)%4,i*4+(j+1)%4))]);n=normals(V,t);t=t if (n*(V-[0,y,cz])).sum()>0 else t[:,::-1];M.add(V,t,np.zeros((len(V),2)),bcx,'plain',0,bone='chest',rough=.35)
            for q in(-.5,-.25,0,.25,.5):
                rr=(max(np.interp(q,th,R)+.012,.17*K)+.009);p=np.array([math.sin(q)*rr*1.04,y+.006,cz+math.cos(q)*rr]);t1=np.array([math.cos(q),0,-math.sin(q)]);V=np.array([p+t1*a_*.013+np.array([0,b_*.013,0]) for a_,b_ in((-1,-1),(1,-1),(1,1),(-1,1))]);M.add(V,np.array([[0,1,2],[0,2,3]]),np.zeros((4,2)),o.get('plate',(.80,.66,.30)),'metal',0,bone='chest',rough=.3,keep=1)
    if o.get('kasa'):
        for sg_ in(1,-1):strip(M,Sf,[(.13*K,ny-.035*K),(.03*K,ny-.20*K),(-.10*K,ny-.36*K),(-.15*K,ny-.44*K)],.115*K,(1,1,1),'cloth',3,.014,sg=sg_,n=16)
    # ---- rank badge: position grid for the artwork
    if o.get('badge'):
        c0=ny-.175*K;s_=.125*K;V=[];Wt=[]
        for j in range(7):
            for i in range(7):p,n,ww=Sf.front((i/6-.5)*2*s_*.86,c0+(j/6-.5)*2*s_*.92,1,16);V.append(p+n*.009);Wt.append(ww)
        V=np.array(V);t=np.array([z for j in range(6) for i in range(6) for z in((j*7+i,j*7+i+1,(j+1)*7+i+1),(j*7+i,(j+1)*7+i+1,(j+1)*7+i))]);V=smooth(V,t,2);M.add(V,t,np.array([(i/6,j/6) for j in range(7) for i in range(7)]),(1,1,1),'art:'+o['badge'],0,np.array(Wt),keep=1)
    if o.get('jang'):  # coat worn over the head: hood tube falling to the thighs
        c=np.array([0,0,J[4][2]]);ha=H_=J[4][1]+.155*K;N=72;R_=26;th=np.linspace(-PI*.80,PI*.80,N);V=[]
        ys=np.linspace(0,1,R_)
        for f in ys:
            y=np.interp(f,[0,.10,.2,.36,.5,1],[ha+.035,ha-.01,ha-.10,sh+.02,sh-.14,hip-.18]);r=np.interp(f,[0,.10,.2,.36,.5,1],[.02,.105,.132,.235,.27,.31])*K
            for q in th:
                q=q+PI;V.append([math.sin(q)*r*(1.0 if f<.3 else 1.12),y,c[2]+math.cos(q)*r*(1.05 if f<.3 else .86)+(.012 if f<.2 else 0)])
        V=np.array(V);t=np.array([z for j in range(R_-1) for i in range(N-1) for z in((j*N+i,(j+1)*N+i,(j+1)*N+i+1),(j*N+i,(j+1)*N+i+1,j*N+i+1))]);n=normals(V,t)
        if (n*(V-[0,sh-.1,0]))[:,[0,2]].sum()<0:t=t[:,::-1]
        hd=(x[:13380][w[:,4]>.5]);hn=normals(b,tris(BF))[:13380][w[:,4]>.5];cc=col_pts(x,J,[(M.p[i]['v'],M.p[i]['t']) for i in range(len(M.p)) if M.p[i]['mat']=='cloth'])
        fix=np.where((V[:,1]>ha-.0)|((np.abs(np.tile(np.arange(N),R_)-(N-1)/2)>(N/2-1.6))&(np.abs(V[:,1]-(sh-.10*K))<.05)))[0];V=drape(V,t,fix,cc,steps=150,scale=1.03,thick=.020,bend=.12);V=smooth(V,t,14,.5)
        from scipy.spatial import cKDTree
        CP=np.r_[cc[0],hd+hn*.030];CN=np.r_[cc[1],hn];ck=cKDTree(CP)
        for _ in range(6): # keep the coat outside the jacket and the hair
            dd,ii=ck.query(V,k=6);s_=((V[:,None]-CP[ii])*CN[ii]).sum(2);push=np.where(dd<.09,.022-s_,0).max(1).clip(0,.05);j=ii[np.arange(len(V)),np.where(dd<.09,.022-s_,-1).argmax(1)];V=smooth(V+CN[j]*push[:,None],t,2,.4)
        nj=smooth(normals(V,t),t,4,.5);nj/=np.linalg.norm(nj,axis=1,keepdims=True);V=V+nj*.008*(1 if (nj*(V-[0,sh-.1,0]))[:,[0,2]].sum()>0 else -1);W=np.zeros((len(V),21));f=np.clip((V[:,1]-sh)/.12,0,1);dn=np.clip((sh-.18-V[:,1])/.4,0,1);W[:,4]=f;W[:,0]=(1-f)*dn*.6;W[:,2]=1-W[:,4]-W[:,0];M.add(V,t,np.c_[np.tile(th*.28,R_),V[:,1]],(1,1,1),'cloth',3,W,aoc=np.full(len(V),.93),two=1)
    return M,J,x,Sf,pt
