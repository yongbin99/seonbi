import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Runs inside Blender's Python: light baking and preview renders.  bl/bin/python bake.py job.npz ...
import bpy,sys,numpy as np,math,time,json
HOURS=[7,9.5,12,14.5,17]
def sun(h):
    ha=(h-12.1)*math.pi/12;la=37.57*math.pi/180;de=23.2*math.pi/180;sy=math.sin(la)*math.sin(de)+math.cos(la)*math.cos(de)*math.cos(ha);e=-math.cos(de)*math.sin(ha);n=math.cos(la)*math.sin(de)-math.sin(la)*math.cos(de)*math.cos(ha);v=np.array([e,sy,-n]);return v/np.linalg.norm(v)
g2b=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def bg(k,c=(1,1,1)):
    n=bpy.context.scene.world.node_tree.nodes;b=next((x for x in n if x.type=='BACKGROUND'),None)
    if b is None:b=n.new('ShaderNodeBackground');o=next((x for x in n if x.type=='OUTPUT_WORLD'),None) or n.new('ShaderNodeOutputWorld');bpy.context.scene.world.node_tree.links.new(b.outputs[0],o.inputs[0])
    b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=k
def material(name,trans=0,rough=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='alb';d=t.nodes.new('ShaderNodeBsdfDiffuse');t.links.new(a.outputs[0],d.inputs[0])
    if trans:
        r=t.nodes.new('ShaderNodeBsdfTranslucent');t.links.new(a.outputs[0],r.inputs[0]);x=t.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=trans;t.links.new(d.outputs[0],x.inputs[1]);t.links.new(r.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0])
    else:t.links.new(d.outputs[0],o.inputs[0])
    return m
def mesh(name,p,n,t,alb,trans=None):
    me=bpy.data.meshes.new(name);me.vertices.add(len(p));me.vertices.foreach_set('co',g2b(p).astype(np.float32).ravel());me.loops.add(len(t)*3);me.loops.foreach_set('vertex_index',t.astype(np.int32).ravel());me.polygons.add(len(t));me.polygons.foreach_set('loop_start',np.arange(0,len(t)*3,3,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(len(t),bool));me.update(calc_edges=True)
    a=me.color_attributes.new('alb','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[alb,np.ones(len(p))].astype(np.float32).ravel())
    if n is not None:me.normals_split_custom_set_from_vertices(g2b(n).astype(np.float32).tolist())
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(bpy.data.materials.get('d') or material('d'))
    if trans is not None and trans.any():me.materials.append(bpy.data.materials.get('tr') or material('tr',.45));me.polygons.foreach_set('material_index',trans[t[:,0]].astype(np.int32))
    return o
def bake(o,spp): # -> per vertex luminance of light arriving
    me=o.data;a=me.color_attributes.get('b') or me.color_attributes.new('b','FLOAT_COLOR','POINT');me.color_attributes.active_color=a;s=bpy.context.scene;s.cycles.samples=spp;s.cycles.use_denoising=False;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=6
    for q in bpy.data.objects:q.select_set(q==o)
    bpy.context.view_layer.objects.active=o
    return a
def run(o,spp,passes):
    a=bake(o,spp);bpy.ops.object.bake(type='DIFFUSE',pass_filter=passes,target='VERTEX_COLORS',margin=0);b=np.empty(len(o.data.vertices)*4,np.float32);o.data.color_attributes['b'].data.foreach_get('color',b);return b.reshape(-1,4)[:,:3]
def bakeall(o,yaw=0,spp=(64,24),lamps=(),hours=HOURS):
    n=len(o.data.vertices);out=np.zeros((n,8),np.float32);bg(1.);c=run(o,spp[0],{'DIRECT','INDIRECT'});out[:,0]=c.mean(1);out[:,7]=np.clip((c[:,0]-c[:,2])/np.maximum(c.mean(1),1e-3),0,1);bg(0.)
    L=bpy.data.lights.new('s','SUN');L.angle=.01;L.energy=math.pi;so=bpy.data.objects.new('s',L);bpy.context.collection.objects.link(so);import mathutils
    for i,h in enumerate(hours):
        d=sun(h);c,s_=math.cos(-yaw),math.sin(-yaw);d=np.array([d[0]*c+d[2]*s_,d[1],-d[0]*s_+d[2]*c]);so.rotation_euler=mathutils.Vector((d[0],-d[2],d[1])).to_track_quat('Z','Y').to_euler();out[:,1+i]=run(o,spp[1],{'INDIRECT'}).mean(1)
    bpy.data.objects.remove(so)
    if len(lamps):
        ls=[]
        for x,y,z,w in lamps:P=bpy.data.lights.new('p','POINT');P.energy=w;P.shadow_soft_size=.06;q=bpy.data.objects.new('p',P);q.location=(x,-z,y);bpy.context.collection.objects.link(q);ls.append(q)
        out[:,6]=run(o,spp[1],{'DIRECT','INDIRECT'}).mean(1)
        for q in ls:bpy.data.objects.remove(q)
    return out
def view(path,eye,to,w=900,h=560,spp=24,hour=9.5,fov=60,sky=(.55,.7,1.),yaw=0):
    import mathutils;s=bpy.context.scene;c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);e=mathutils.Vector((eye[0],-eye[2],eye[1]));t=mathutils.Vector((to[0],-to[2],to[1]));co.location=e;co.rotation_euler=(e-t).to_track_quat('Z','Y').to_euler();c.angle=math.radians(fov);c.clip_start=.02;s.camera=co;bg(.9,sky);d=sun(hour);cs,sn=math.cos(-yaw),math.sin(-yaw);d=np.array([d[0]*cs+d[2]*sn,d[1],-d[0]*sn+d[2]*cs])
    L=bpy.data.lights.new('v','SUN');L.energy=4;L.angle=.01;L.color=(1,.93,.82);so=bpy.data.objects.new('v',L);bpy.context.collection.objects.link(so);so.rotation_euler=mathutils.Vector((d[0],-d[2],d[1])).to_track_quat('Z','Y').to_euler();s.render.resolution_x=w;s.render.resolution_y=h;s.render.filepath=path;s.cycles.samples=spp;s.cycles.use_denoising=True;s.view_settings.view_transform='AgX';bpy.ops.render.render(write_still=True);bpy.data.objects.remove(so);bpy.data.objects.remove(co)
# mean linear albedo of each surface layer, for bounce colour
LAY=None
def layalb():
    global LAY
    if LAY is None:
        import os
        LAY=np.load(ROOT+'/blend/layalb.npy')
    return LAY
def albedo(c):
    a=c[:,:3].copy();l=c[:,3].astype(int);T=layalb();k=l<16;a[k]*=T[l[k]];a[~k]*=.45;return np.clip(a,.01,.92)

def texmat(name,layer,art=None): # preview material with the real sheets
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;N=t.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');b=N.new('ShaderNodeBsdfPrincipled');b.inputs['Roughness'].default_value=.8;uv=N.new('ShaderNodeUVMap');uv.uv_map='uv';a=N.new('ShaderNodeVertexColor');a.layer_name='tint';im=N.new('ShaderNodeTexImage');mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
    im.image=IM(('t%d'%layer) if layer<16 else art);t.links.new(uv.outputs[0],im.inputs[0]);t.links.new(im.outputs[0],mx.inputs[6]);t.links.new(a.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
    if layer==4: # paint: the tint only where paint is left
        k=N.new('ShaderNodeTexImage');k.image=IM('m4',False);t.links.new(uv.outputs[0],k.inputs[0]);t.links.new(k.outputs[0],mx.inputs[0])
    if layer<16:
        n=N.new('ShaderNodeTexImage');n.image=IM('n%d'%layer,False);t.links.new(uv.outputs[0],n.inputs[0]);nm=N.new('ShaderNodeNormalMap');nm.uv_map='uv';t.links.new(n.outputs[0],nm.inputs[1]);t.links.new(nm.outputs[0],b.inputs['Normal'])
    if layer==8:
        r=N.new('ShaderNodeBsdfTranslucent');t.links.new(mx.outputs[2],r.inputs[0]);x=N.new('ShaderNodeMixShader');x.inputs[0].default_value=.45;t.links.new(b.outputs[0],x.inputs[1]);t.links.new(r.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0])
    else:t.links.new(b.outputs[0],o.inputs[0])
    return m
PV=WORK+'/b/tex/'
def IM(k,col=True):
    if k in bpy.data.images:return bpy.data.images[k]
    i=bpy.data.images.load(PV+k+'.jpg');i.name=k
    if not col:i.colorspace_settings.name='Non-Color'
    return i
def texmesh(d,name='m'):
    c=d['c'];o=mesh(name,d['p'],d['n'],d['t'],c[:,:3]);me=o.data;me.materials.clear();u=me.uv_layers.new(name='uv');vi=d['t'].ravel();q=d['u'][vi].copy();ar=c[vi,3]>=40;hq=c[vi,3]>41.5;q[:,1]=np.where(hq,1-q[:,1]*0.344186,np.where(ar,1-q[:,1],q[:,1]));u.data.foreach_set('uv',q.astype(np.float32).ravel());a=me.color_attributes.new('tint','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c[:,:3],np.ones(len(c))].astype(np.float32).ravel())
    L=c[d['t'][:,0],3].astype(int);ix=np.zeros(len(L),np.int32)
    for i,l in enumerate(np.unique(L)):
        n='L%d'%l;me.materials.append(bpy.data.materials.get(n) or texmat(n,int(l) if l<16 else 99,{40:'art',41:'art',42:'hart'}.get(int(l))));ix[L==l]=i
    me.polygons.foreach_set('material_index',ix);me.update();return o
