import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# preview: bl/bin/python prev.py in.npz out.png yaw "ex,ey,ez,tx,ty,tz[,fov]" ...
import sys;sys.path.insert(0,ROOT+'/blend')
import numpy as np,bake,bpy
S=WORK+'/b/';ds=[np.load(S+k+'.npz') for k in sys.argv[1].split('+')];s=bake.reset();s.render.threads_mode='FIXED';s.render.threads=2
[bake.texmesh(d) for d in ds]
for d in ds:
    for x,y,z,w_ in d['lamps']:pass;g=np.array([[-30,0,-30],[30,0,-30],[30,0,30],[-30,0,30]],float);bake.mesh('g',g,None,np.array([[0,2,1],[0,3,2]]),np.tile([.42,.32,.2],(4,1)))
s.view_settings.exposure=1.1
for i,v in enumerate(sys.argv[4:]):
    q=[float(x) for x in v.split(',')];s.view_settings.exposure=q[7] if len(q)>7 else 1.1;bake.view(f'{S}{sys.argv[2]}{i}.png',q[:3],q[3:6],fov=q[6] if len(q)>6 else 60,yaw=float(sys.argv[3]),spp=int(__import__('os').environ.get('SPP','12')),w=800,h=512)
