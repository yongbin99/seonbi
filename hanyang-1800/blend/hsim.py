import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# people, step 3 (Blender): cloth simulation of every garment over the moving body, two loops, second one kept
import bpy,sys,numpy as np,struct,time,os
OUT=WORK+'/h/'
def pc2(f,A):
    with open(f,'wb') as h:h.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,A.shape[1],0.,1.,A.shape[0]));h.write(np.stack([A[...,0],-A[...,2],A[...,1]],-1).astype('<f4').tobytes())
def obj(n,v,t):
    me=bpy.data.meshes.new(n);me.from_pydata(np.c_[v[:,0],-v[:,2],v[:,1]].tolist(),[],t.tolist());o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o
def cache(o,n,A):
    f=OUT+n+'.pc2';pc2(f,A);m=o.modifiers.new('c','MESH_CACHE');m.cache_format='PC2';m.filepath=f;m.frame_start=1;m.interpolation='LINEAR';m.play_mode='SCENE';m.deform_mode='OVERWRITE'
ONLY=os.environ.get('ONLY') # redo one garment, keep the others
def run(nm):
    z=np.load(OUT+nm+'_sim.npz');bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;pre=int(z['pre']);n=int(z['n']);loop=lambda A:np.concatenate([A[:pre],A[pre:],A[pre:],A[pre:pre+1]]);tot=pre+2*n+1;sc.frame_start=1;sc.frame_end=tot;sc.render.fps=28
    B=loop(z['body']);bo=obj('body',B[0],z['bt']);cache(bo,nm+'_body',B);bo.modifiers.new('k','COLLISION');bo.collision.thickness_outer=.004;bo.collision.thickness_inner=.12;bo.collision.cloth_friction=8;res={}
    if 'floor' in z.files: # the skirt comes to lie on the ground
        fl=obj('floor',np.array([[-3,0,-3],[3,0,-3],[3,0,3],[-3,0,3]],float),np.array([[0,2,1],[0,3,2]]));fl.modifiers.new('k','COLLISION');fl.collision.thickness_outer=.006;fl.collision.cloth_friction=12
    gs=[g for g in('pants','skirt','top') if g+'_v' in z.files]
    if ONLY:gs=[ONLY];old=np.load(OUT+nm+'_out.npz');res={g:old[g] for g in old.files if g!=ONLY}
    for g in gs:
        A=loop(z[g+'_a']);o=obj(g,A[0],z[g+'_t']);cache(o,nm+'_'+g,A);vg=o.vertex_groups.new(name='pin');p=z[g+'_p']
        if ONLY or (g=='pants' and 'sit' in z.files):p=np.maximum(p,.30) # seated: hold the trousers near their fitted place so they cannot slide off the thighs
        for w in np.unique(np.round(p,2)):
            if w>0:vg.add(np.where(np.round(p,2)==w)[0].tolist(),float(w),'REPLACE')
        if not(g=='pants' and 'fix' in z.files): # on the knees the trousers are caught between calf and thigh, and hidden: they keep their fitted shape
            c=o.modifiers.new('cl','CLOTH');s=c.settings;s.quality=6;s.mass=.18 if g!='skirt' else .16;s.tension_stiffness=s.compression_stiffness=22;s.shear_stiffness=8;s.bending_stiffness=.35 if g!='skirt' else .22;s.tension_damping=s.compression_damping=6;s.shear_damping=5;s.bending_damping=.5;s.air_damping=1.6;s.vertex_group_mass='pin';s.pin_stiffness=1;q=c.collision_settings;q.collision_quality=3;q.distance_min=.005;q.use_self_collision=True;q.self_distance_min=.0035;q.self_friction=5;c.point_cache.frame_start=1;c.point_cache.frame_end=tot
        t0=time.time();rec=[];nv=len(A[0])
        for f in range(1,tot+1):
            sc.frame_set(f)
            if f>pre+n-3:e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());b=np.empty(nv*3,np.float32);e.data.vertices.foreach_get('co',b);b=b.reshape(-1,3);rec.append(np.c_[b[:,0],b[:,2],-b[:,1]])
        rec=np.array(rec);L=rec[3:3+n].copy();first=rec[3];nxt=rec[3+n] if len(rec)>3+n else rec[-1] # last frames ease into the start of the loop
        K=max(6,n//4)
        for i in range(K):w=(i+1)/K;w=w*w*(3-2*w);L[n-K+i]+=(first-nxt)*w
        if g=='pants' and 'sit' in z.files:q=z['pants_a'][pre:];d=L-q;L=q+d*np.minimum(1,.03/np.maximum(np.linalg.norm(d,axis=2,keepdims=True),1e-6)) # never further than this from the fitted place: else the knees come through
        res[g]=L;print(nm,g,nv,'%.0fs'%(time.time()-t0),'step',float(np.linalg.norm(L[1]-L[0],axis=1).max()),flush=True)
        if g=='pants': # the jacket falls over the trousers
            o.modifiers.new('k','COLLISION');o.collision.thickness_outer=.003;o.collision.thickness_inner=.02;o.collision.cloth_friction=6
    np.savez(OUT+nm+'_out.npz',**res)
    for f in os.listdir(OUT):
        if f.startswith(nm+'_') and f.endswith('.pc2'):os.remove(OUT+f)
for a in sys.argv[1:]:run(a)
