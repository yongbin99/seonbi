import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# bl/bin/python dobake.py threads job...   job = name|part|yaw|context  -> b/<name>.L.npy (light for every expanded vertex of part)
import sys,time;sys.path.insert(0,ROOT+'/blend')
import numpy as np,bake,bpy
B=WORK+'/b/'
def boxes(L):
    P=[];T=[]
    for x0,y0,z0,x1,y1,z1 in L:
        k=len(P);P+=[[x,y,z] for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];T+=[[k+a for a in f] for f in((0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3))]
    return np.array(P,float),np.array(T)
def smooth(L,p,n,t,it=2): # average with neighbours that face the same way; also joins doubled points
    e=np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]];e=e[(n[e[:,0]]*n[e[:,1]]).sum(1)>.9];d=np.linalg.norm(p[e[:,0]]-p[e[:,1]],axis=1);w=np.exp(-d/.25)
    for _ in range(it):
        A=L.copy();W=np.ones(len(L))
        for a,b in((0,1),(1,0)):
            for c in range(L.shape[1]):A[:,c]+=np.bincount(e[:,a],w*L[e[:,b],c],len(L))
            W+=np.bincount(e[:,a],w,len(L))
        L=A/W[:,None]
    return L
th=int(sys.argv[1])
for j in sys.argv[2:]:
    name,part,yaw,ctx=j.split('|');t0=time.time();s=bake.reset();s.render.threads_mode='FIXED';s.render.threads=th;d=np.load(B+part+'.npz');mk=lambda d,n:bake.mesh(n,d['p'],d['n'],d['t'],bake.albedo(d['c']),np.floor(d['c'][:,3])==8)
    o=mk(d,'m');g=np.array([[-60,0,-60],[60,0,-60],[60,0,60],[-60,0,60]],float);bake.mesh('g',g,None,np.array([[0,2,1],[0,3,2]]),np.tile([.40,.30,.19],(4,1)));lam=d['lamps']
    for c in ctx.split('+'):
        if c=='row':
            P,T=boxes([(6.62,0,-2.7,20,3.6,2.7),(-20,0,-2.7,-6.62,3.6,2.7),(6.62,2.8,-3.8,20,3.1,3.8),(-20,2.8,-3.8,-6.62,3.1,3.8),(-20,0,27,20,4.2,33)]);bake.mesh('n',P,None,T,np.tile([.18,.14,.10],(len(P),1)))
        elif c and c!='-':q=np.load(B+c+'.npz');mk(q,c);lam=np.r_[lam,q['lamps']]
    L=bake.bakeall(o,float(yaw),(96,32),lam);L=smooth(np.nan_to_num(L),d['p'],d['n'],d['t']);np.save(B+name+'.L.npy',L.astype(np.float32));print(name,len(L),'mean',L.mean(0).round(3).tolist(),'max',L.max(0).round(2).tolist(),'%.0fs'%(time.time()-t0),flush=True)
