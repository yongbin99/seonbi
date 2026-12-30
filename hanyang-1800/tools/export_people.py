# people.pkl -> jongno/data/people.bin: levels of detail, quantised vertices
import sys,os,json,pickle,struct,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,fast_simplification as fs
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor
from build_people import C1,ROOT_ as R
MAT={'cloth':0,'plain':1,'metal':2,'straw':3,'misc':4,'ym':5,'mm':6,'om':7,'yf':8,'mf':9,'of':10,'bm':11,'bf':12,'hide':13}
def weld(p):
    """merge vertices with equal position/uv/normal"""
    k=np.round(np.c_[p['v']*4e4,p['n']*30,p['u']*4e3,p['c']*200]).astype(np.int64);_,i,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();t=inv[p['t']];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];return {**p,'v':p['v'][i],'n':p['n'][i],'u':p['u'][i],'c':p['c'][i],'a':p['a'][i],'W':p['W'][i],'t':t}
def dec(p,ratio,uvw):
    p=weld(p);nt=len(p['t'])
    if ratio>=.97 or nt<24:return p
    v,t=fs.simplify(p['v'].astype(np.float32),p['t'].astype(np.int32),target_reduction=float(np.clip(1-ratio,0,.985)),agg=5)
    if len(t)<2:return None
    from mh import normals
    n=normals(v,t);f=.02;d,i=cKDTree(np.c_[p['v'],p['n']*f]).query(np.c_[v,n*f]);u=p['u'][i]
    if uvw and len(t): # textured parts: give every triangle uvs from one side of a seam
        e=np.abs(u[t]-u[np.roll(t,1,1)]).max((1,2));bad=np.where(e>.25)[0]
        if len(bad):
            c=v[t[bad]].mean(1);_,j=cKDTree(p['v']).query(c);nv=len(v);V=[v];U=[u];I=[i];t=t.copy()
            for k,(b,j0) in enumerate(zip(bad,j)):
                m=np.where(np.abs(p['u']-p['u'][j0]).max(1)<.2)[0];_,l=cKDTree(p['v'][m]).query(v[t[b]]);V.append(v[t[b]]);U.append(p['u'][m[l]]);I.append(m[l]);t[b]=np.arange(3)+nv;nv+=3
            v=np.concatenate(V);u=np.concatenate(U);i=np.concatenate(I)
    return {**p,'v':v,'t':t,'n':p['n'][i],'u':u,'c':p['c'][i],'a':p['a'][i],'W':p['W'][i]}
def lod(parts,target,lv):
    tot=sum(len(p['t']) for p in parts);out=[]
    imp=lambda p:(2.2 if p['mat'] in('ym','mm','om','yf','mf','of') else 1.4 if p['slot']==9 else 1.3 if p.get('keep') else 1.0)
    w=sum(len(p['t'])*imp(p) for p in parts)
    for p in parts:
        ext=np.ptp(p['v'],0).max();nt=len(p['t'])
        if lv==2 and (ext<.09 or p['mat']=='metal'):continue
        if lv==1 and ext<.03:continue
        r=min(1,target/w*imp(p));m=p['mat']
        if p['mat']=='misc' and p.get('grp')==2:r=1 if lv==0 else .34 if lv==1 else 0
        if p['mat']=='misc' and not p.get('grp') :r=1 if lv==0 else .4 if lv==1 else 0
        if r==0:continue
        if lv==0 and (nt<900 or p.get('keep') or p.get('two')) and nt<9000:r=1
        if lv==1 and p.get('two'):r=max(r,.5)
        q=None
        if r<.97 and p['mat']=='misc' and (p.get('grp')!=1): # cards: drop some instead of decimating
            q=p if lv==1 and not p.get('grp') else None
            if q is None:
                n=8;k=nt//n;s=np.repeat(np.arange(k)%3==0,n);q=weld({**p,'t':p['t'][:k*n][s]})
        else:q=dec(p,r if nt*r>14 else min(1,14/nt),p['mat'] not in('cloth','plain','metal','straw'))
        if q is not None and len(q['t']):out.append(q)
    return out
def enc(parts,off):
    P=[];T=[];k=0
    for p in parts:
        n=len(p['v']);W=p['W'];o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);wq=np.round(w*255).astype(int);wq[:,0]+=255-wq.sum(1)
        r=np.zeros(n,dtype=[('p','<i2',4),('n','i1',4),('u','<i2',2),('c','u1',4),('m','u1',4),('bi','u1',4),('bw','u1',4)])
        r['p'][:,:3]=np.clip(np.round((p['v']-off)*8192),-32767,32767);nn=p['n']/np.maximum(np.linalg.norm(p['n'],axis=1,keepdims=True),1e-9);r['n'][:,:3]=np.round(nn*127);u=p['u'].copy()
        if p['mat'] in('cloth','plain','metal','straw'):u=np.clip(u,-7.9,7.9)
        r['u']=np.round(u*4096);r['c'][:,:3]=np.clip(np.round(p['c']*255),0,255);r['c'][:,3]=np.round(np.clip(p['a'],0,1)*255);r['m'][:,0]=MAT[p['mat']];r['m'][:,1]=p['slot'];r['m'][:,2]=p.get('grp',0);r['m'][:,3]=round(p['rough']*255);r['bi']=o;r['bw']=wq;P.append(r);T.append(p['t']+k);k+=n
    return np.concatenate(P),np.concatenate(T).astype('<u2').ravel()
def job(a):
    kind,k,parts,J,meta=a;off=np.zeros(3) if kind!='head' else J[4];bad=[p for p in parts if p['mat'].startswith('art')];parts=[p for p in parts if not p['mat'].startswith('art')]
    if kind=='body' and k!='Wgrap': # the undershirt: skin beside the neck is covered with white cloth
        o=[]
        for p in parts:
            if p['mat'] in('bm','bf') and 1000<len(p['t'])<2500:
                c=p['v'][p['t']].mean(1);d=J[4]-J[3];t=np.clip(((c-J[3])@d)/(d@d),-1,1);r=np.linalg.norm(c-J[3]-t[:,None]*d,axis=1);h=(J[4][1]-J[3][1])/.0915;m=(r>.072*h)&(c[:,1]<J[3][1]+.035*h)&(c[:,2]<J[3][2]+.05*h)
                o.append({**p,'t':p['t'][~m]});m.any() and o.append({**p,'t':p['t'][m],'mat':'cloth','slot':0,'c':np.full_like(p['c'],.93),'keep':1})
            else:o.append(p)
        parts=o
    T={'body':(15000,3000,650),'head':(5200,1000,220),'beast':(6500,1800,500)}[kind];L=[enc(lod(parts,t,i),off) for i,t in enumerate(T)]
    b=[dict(v=p['v'].round(4).ravel().tolist(),u=p['u'].round(3).ravel().tolist(),t=p['t'].ravel().tolist()) for p in bad];return kind,k,L,J,meta,b
if __name__=='__main__':
    t0=time.time();bd,hd=pickle.load(open(C1,'rb'));jobs=[('body',k,p,J,{}) for k,(p,J) in bd.items()]+[('head',k,p,J,m) for k,(p,J,m) in hd.items()]
    f=C1.replace('people','beasts')
    if os.path.exists(f):jobs+=[('beast',k,p,J,{}) for k,(p,J) in pickle.load(open(f,'rb')).items()]
    H={'body':{},'head':{},'beast':{}};bl=[];o=0
    def put(b):
        global o
        b+=b'\0'*(-len(b)%4);s=o;bl.append(b);o+=len(b);return s
    with ProcessPoolExecutor(4) as ex:
        for kind,k,L,J,meta,b in ex.map(job,jobs):
            l=[]
            for v,i in L:
                e=dict(nv=len(v),ni=len(i),i=put(i.tobytes()));
                for f in v.dtype.names:e[f]=put(v[f].tobytes())
                l.append(e)
            H[kind][k]=dict(J=np.round(J,4).tolist(),l=l,**meta,**({'badge':b[0]} if b else {}))
    j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-len(j)%4);open(R+'/jongno/data/people.bin','wb').write(struct.pack('<I',len(j))+j+b''.join(bl));print('MB',round((o+len(j))/1e6,2),{k:[(e['nv'],e['ni']//3) for e in v['l']] for k,v in list(H['body'].items())[:3]+list(H['head'].items())[:2]},round(time.time()-t0,1))
