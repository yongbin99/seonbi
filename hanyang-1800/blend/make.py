import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
import sys,time,numpy as np,importlib;sys.path.insert(0,ROOT+'/blend')
S=WORK+'/b/'
mod,out=sys.argv[1],sys.argv[2];kw=eval('dict('+(sys.argv[3] if len(sys.argv)>3 else '')+')')
t=time.time();m=importlib.import_module(mod).build(**kw);p,n,u,c,tr=m.arrays();import pickle;pickle.dump(m,open(S+out+'.pkl','wb'));e=m.expand();ni=len(p)
if e:p,n,u,c,tr=[np.concatenate([a,b+(ni if i==4 else 0)]) for i,(a,b) in enumerate(zip((p,n,u,c,tr),e[:5]))]
np.savez(S+out+'.npz',p=p.astype(np.float32),n=n.astype(np.float32),u=u.astype(np.float32),c=c.astype(np.float32),t=tr.astype(np.int32),col=np.array(m.col).reshape(-1,6),fl=np.array(m.fl).reshape(-1,5),lamps=np.array(m.lamps).reshape(-1,4) if len(m.lamps) else np.zeros((0,4)))
f=np.cross(p[tr[:,1]]-p[tr[:,0]],p[tr[:,2]]-p[tr[:,0]]);a=np.linalg.norm(f,axis=1);ok=((f*n[tr].sum(1)).sum(1)>0)[a>1e-9].mean();print(out,len(p),'verts',ni,'own',sum(len(i[2]) for i in m.inst),'copies',len(tr),'tris','facing ok %.3f'%ok,'nan',np.isnan(p).any() or np.isnan(n).any(),p.min(0).round(2),p.max(0).round(2),'%.1fs'%(time.time()-t))
