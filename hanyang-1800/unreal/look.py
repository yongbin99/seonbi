"""Preview renders of kit models with the pictures meant for Unreal: bl/bin/python unreal/look.py out.png width height spp "name,x,y,z,r;name,..." "ex,ey,ez,tx,ty,tz,fov" [...]; instead of the list of models "city:60" shows everything planned within 60 m, people and animals as they are at TIME (seconds); BANKS: metres at which water and river banks still show (900); OPEN: by how many stops the eye has opened in a dark room   (names of $HANYANG_WORK/b/<name>.pkl)"""
import bpy,os,sys,pickle,math,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT+'/blend');W=os.environ.get('HANYANG_WORK',ROOT+'/work');TX=HERE+'/Hanyang/Source/tex/'
sys.path.insert(0,HERE);import touch,motion,walks
def pic(n,srgb):
    f=next((TX+n+e for e in('.png','.jpg') if os.path.exists(TX+n+e)),None)
    if not f:return None
    i=bpy.data.images.load(f,check_existing=True);i.colorspace_settings.name='sRGB' if srgb else 'Non-Color'
    if n[1:3]=='15':i.alpha_mode='CHANNEL_PACKED' # heights, not transparency: must not darken the colour
    return i
def earth(m,N,K,p,a): # the same mixing rule as M_Ground in build_jongno.py
    uv=N.new('ShaderNodeUVMap');sp=N.new('ShaderNodeSeparateXYZ');K.new(a.outputs['Vector'],sp.inputs[0])
    def mth(o,x,y,c=0,cl=False):
        n=N.new('ShaderNodeMath');n.operation=o;n.use_clamp=cl
        for i,v in enumerate((x,y,c)):
            if isinstance(v,(int,float)):n.inputs[i].default_value=v
            else:K.new(v,n.inputs[i])
        return n.outputs[0]
    def tex(n,s,srgb):
        q=N.new('ShaderNodeVectorMath');q.operation='SCALE';q.inputs['Scale'].default_value=s;K.new(uv.outputs[0],q.inputs[0]);x=N.new('ShaderNodeTexImage');x.image=pic(n,srgb);K.new(q.outputs[0],x.inputs[0]);return x
    A,B,C=[tex(f'a{k}',s,True) for k,s in((150,.7),(151,.55),(152,.9))];nA,nB,nC=[tex(f'n{k}',s,False) for k,s in((150,.7),(151,.55),(152,.9))];M=tex('a150',.06,True)
    sharp=lambda v,h,k:mth('MULTIPLY_ADD',mth('SUBTRACT',mth('MULTIPLY_ADD',h,k,v),.5+k/2),4.,.5,True)
    wb=sharp(sp.outputs[0],B.outputs['Alpha'],.7);wc=mth('MULTIPLY',sharp(sp.outputs[1],C.outputs['Alpha'],.7),mth('SUBTRACT',1,wb))
    def mix(f,x,y):n=N.new('ShaderNodeMix');n.data_type='RGBA';K.new(f,n.inputs[0]);K.new(x,n.inputs[6]);K.new(y,n.inputs[7]);return n.outputs[2]
    P1,P2=tex('a151',2/11.7,True),tex('a152',2/41.,True)
    def patch(c): # damp and trampled places dark, dust and ash pale
        f=mth('MULTIPLY_ADD',mth('SUBTRACT',mth('ADD',P1.outputs['Alpha'],P2.outputs['Alpha']),1.),1.5,.5,True);o=mix(f,rgb(.62,.62,.64),rgb(1.24,1.18,1.06));n=N.new('ShaderNodeVectorMath');n.operation='MULTIPLY';K.new(c,n.inputs[0]);K.new(o,n.inputs[1]);return n.outputs[0]
    def rgb(*v):n=N.new('ShaderNodeRGB');n.outputs[0].default_value=(*v,1);return n.outputs[0]
    # what grows (fourth number): undergrowth, granite, fields
    G,H,F=tex('a154',2/3.1,True),tex('a155',2/9.,True),tex('a156',2/2.8,True);nG,nH,nF=tex('n154',2/3.1,False),tex('n155',2/9.,False),tex('n156',2/2.8,False);v=a.outputs['Alpha']
    clip=lambda x:mth('MULTIPLY_ADD',x,1.,0.,True);wg=sharp(clip(v),G.outputs['Alpha'],.7);wh=sharp(clip(mth('SUBTRACT',v,1.)),H.outputs['Alpha'],.5);wf=sharp(clip(mth('MULTIPLY',v,-1.)),P1.outputs['Alpha'],.4)
    c=mix(wb,mix(wc,A.outputs['Color'],C.outputs['Color']),B.outputs['Color']);w=sp.outputs[2];d=mth('MULTIPLY',mth('SUBTRACT',1.,mth('MULTIPLY',w,.55)),mth('MULTIPLY_ADD',M.outputs['Alpha'],.5,.78));q=N.new('ShaderNodeVectorMath');q.operation='SCALE';c=patch(c)
    L1=mth('SUBTRACT',sp.outputs[1],1.,0,True);S1,S2=tex('a10',2/2.6,True),tex('a09',2/3.1,True);nS=tex('n10',2/2.6,False);ws=mth('MULTIPLY',L1,3.,0,True);wv=mth('MULTIPLY_ADD',L1,-4.,3.4,True);t_=N.new('ShaderNodeVectorMath');t_.operation='MULTIPLY';K.new(mix(wv,S1.outputs['Color'],S2.outputs['Color']),t_.inputs[0]);K.new(rgb(1.05,1.02,.94),t_.inputs[1]);c=mix(ws,c,t_.outputs[0]);c=mix(wh,mix(wg,mix(wf,c,F.outputs['Color']),G.outputs['Color']),H.outputs['Color']);K.new(c,q.inputs[0]);K.new(d,q.inputs['Scale']);K.new(q.outputs[0],p.inputs['Base Color']);K.new(mth('SUBTRACT',.95,mth('MULTIPLY',w,.62)),p.inputs['Roughness'])
    s=N.new('ShaderNodeSeparateColor');K.new(mix(wh,mix(wg,mix(wf,mix(ws,mix(wb,mix(wc,nA.outputs['Color'],nC.outputs['Color']),nB.outputs['Color']),nS.outputs['Color']),nF.outputs['Color']),nG.outputs['Color']),nH.outputs['Color']),s.inputs[0]);g=N.new('ShaderNodeCombineColor');K.new(s.outputs[0],g.inputs[0]);K.new(mth('SUBTRACT',1,s.outputs[1]),g.inputs[1]);K.new(s.outputs[2],g.inputs[2]);o=N.new('ShaderNodeNormalMap');K.new(g.outputs[0],o.inputs['Color']);K.new(o.outputs[0],p.inputs['Normal']);return m
def material(l):
    m=bpy.data.materials.new(f'L{l:02d}');m.use_nodes=True;t=m.node_tree;N,K=t.nodes,t.links;p=N['Principled BSDF'];a=N.new('ShaderNodeAttribute');a.attribute_name='tint';im=pic('a%02d'%({41:40,112:12,113:12}.get(l,l)),True);c=a.outputs['Color'];p.inputs['Roughness'].default_value=.85
    if l==153:p.inputs['Roughness'].default_value=.05;K.new(a.outputs['Color'],p.inputs['Base Color']);return m
    if l==150:return earth(m,N,K,p,a)
    if im and l!=41:
        x=N.new('ShaderNodeTexImage');x.image=im;q=N.new('ShaderNodeVectorMath');q.operation='MULTIPLY';K.new(x.outputs['Color'],q.inputs[0]);K.new(a.outputs['Color'],q.inputs[1]);c=q.outputs[0]
        if l in(57,112,113) or l>120:d=N.new('ShaderNodeAttribute');d.attribute_type='OBJECT';d.attribute_name='dye%d'%(1 if l==57 else l-111 if l<120 else 3);e=N.new('ShaderNodeVectorMath');e.operation='MULTIPLY';K.new(c,e.inputs[0]);K.new(d.outputs['Vector'],e.inputs[1]);c=e.outputs[0]
        if im.channels==4 and l>49:K.new(x.outputs['Alpha'],p.inputs['Alpha'])
    K.new(c,p.inputs['Base Color']);n=pic('n%02d'%l,False)
    if n:x=N.new('ShaderNodeTexImage');x.image=n;s=N.new('ShaderNodeSeparateColor');v=N.new('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;g=N.new('ShaderNodeCombineColor');K.new(x.outputs['Color'],s.inputs[0]);K.new(s.outputs[1],v.inputs[1]);K.new(s.outputs[0],g.inputs[0]);K.new(v.outputs[0],g.inputs[1]);K.new(s.outputs[2],g.inputs[2]);o=N.new('ShaderNodeNormalMap');K.new(g.outputs[0],o.inputs['Color']);K.new(o.outputs[0],p.inputs['Normal'])
    k=pic('m%02d'%l,False)
    if k and l not in(4,):x=N.new('ShaderNodeTexImage');x.image=k;s=N.new('ShaderNodeSeparateColor');K.new(x.outputs['Color'],s.inputs[0]);K.new(s.outputs[0],p.inputs['Roughness'])
    if l==13:p.inputs['Metallic'].default_value=.85
    if l==41:K.new(a.outputs['Color'],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=2
    return m
_M={}
def mesh(name,p,n,u,c,t,grow=None):
    lay=np.floor(c[:,3]).astype(int);lay=np.where(lay>=200,lay-200,np.where(lay>=64,lay-64,lay));p=p[:,[0,2,1]]*[1,-1,1];n=n[:,[0,2,1]]*[1,-1,1];me=bpy.data.meshes.new(name);me.vertices.add(len(p));me.vertices.foreach_set('co',p.astype(np.float32).ravel());me.loops.add(t.size);me.loops.foreach_set('vertex_index',t.ravel().astype(np.int32));me.polygons.add(len(t));me.polygons.foreach_set('loop_start',np.arange(0,t.size,3,dtype=np.int32));me.update()
    uv=me.uv_layers.new(name='uv');q=u[t.ravel()].copy();q[lay[t.ravel()]==42,1]*=.344186;q[:,1]=1-q[:,1];me.uv_layers[0].data.foreach_set('uv',q.astype(np.float32).ravel());a=me.color_attributes.new('tint','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c[:,:3],np.zeros(len(c)) if grow is None else grow].astype(np.float32).ravel())
    tl=lay[t[:,0]];ix=np.zeros(len(t),np.int32)
    for i,l in enumerate(np.unique(tl)):_M.setdefault(int(l),None);_M[int(l)]=_M[int(l)] or material(int(l));me.materials.append(_M[int(l)]);ix[tl==l]=i
    me.polygons.foreach_set('material_index',ix);me.polygons.foreach_set('use_smooth',np.ones(len(t),bool));
    if name[:3]!='C_g':me.normals_split_custom_set_from_vertices((n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)).tolist())
    return me
def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;N=w.node_tree;b=N.nodes['Background'];b.inputs[0].default_value=(.45,.62,1,1);b.inputs[1].default_value=.55;l=bpy.data.lights.new('s','SUN');l.energy=4.2;l.angle=.01;l.color=(1,.93,.82);o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(48),0,math.radians(35));s.collection.objects.link(o);s.view_settings.view_transform='AgX';s.view_settings.exposure=.35+float(os.environ.get('OPEN','0'));return s
LIVE=[];_R={}
def moment(T): # moves everyone to where they are after T seconds, the way M_Move in build_jongno.py and crowd.py do
    import mathutils as mu
    for o,k,v,f,w,s,e in LIVE:
        if k not in _R:p,n,u,c,t=touch.load(k);d=np.load(motion.B+k+'.mov.npz');_R[k]=p,d['D'][:,d['i']],d['V'][:,d['i']].astype(np.float32)
        if o.data.users>1:o.data=o.data.copy()
        p,D,V=_R[k];q=((T*v+f)%1)*32;a=int(q)%32;b=(a+1)%32;q%=1;g=(p+D[a]*(1-q)+D[b]*q)[:,[0,2,1]]*[1,-1,1];o.data.vertices.foreach_set('co',g.astype(np.float32).ravel());h=(V[a]*(1-q)+V[b]*q)[:,[0,2,1]]*np.float32([1,-1,1]);o.data.normals_split_custom_set_from_vertices((h/np.maximum(np.linalg.norm(h,axis=1,keepdims=True),1e-6)).tolist());o.data.update()
        if w:(x,y,z),r=walks.place_at(w,s+w['v']*T,e);o.location=(x,-z,y);o.rotation_quaternion=mu.Quaternion((0,0,1),r)
_C={}
def put(k,x=0,y=0,z=0,r=0,mir=1,sx=0,sz=0): # sx, sz: slope of the ground east and south
    if k not in _C:_C[k]=mesh(k,*touch.load(k),grow=touch.grown(k) if k[:2]=='C_' else None)
    o=bpy.data.objects.new(k,_C[k]);o['dye1']=o['dye2']=o['dye3']=(1.,1.,1.);o.location=(x,-z,y);o.scale=(mir,1,1);o.rotation_mode='QUATERNION';import mathutils as mu;o.rotation_quaternion=mu.Vector((0,0,1)).rotation_difference(mu.Vector((-sx,sz,1)))@mu.Quaternion((0,0,1),r);bpy.context.scene.collection.objects.link(o);return o
def shoot(out,w,h,spp,v):
    import mathutils;s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=24;s.render.resolution_x,s.render.resolution_y=w,h;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('THREADS','4'))
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);e=mathutils.Vector((v[0],-v[2],v[1]));t=mathutils.Vector((v[3],-v[5],v[4]));o.location=e;o.rotation_euler=(t-e).to_track_quat('-Z','Y').to_euler();c.angle=math.radians(v[6] if len(v)>6 else 55);c.clip_end=9000;s.camera=o;s.render.filepath=out;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
def city(ex,ez,R,tx=None,tz=None): # everything of layout.json and plan.json near a point (and roughly in view)
    import json;L=json.load(open(HERE+'/layout.json'));P=json.load(open(HERE+'/plan.json'));f=math.hypot(tx-ex,tz-ez) if tx is not None else 0
    def ok(x,z,m=0):
        a,b=x-ex,z-ez;d=math.hypot(a,b);return d<R+m and (not f or d<9+m or (a*(tx-ex)+b*(tz-ez))/f/d>.45)
    for n,x,y,z,r in L['sites']:
        if ok(x,z,9):[put(k,x,y,z,r) for k in n]
    for h in L['houses']:
        k,x,y,z,r,m=h[:6]
        if ok(x,z,9) and not any(math.hypot(x-s[1],z-s[3])<1 for s in L['sites'] if s[0][0] in('shop','shop_s','house','bell')):put('H_'+k,x,y,z,r,m)
    for o in P['things']:
        if ok(o[1],o[3]):put(o[0],*o[1:5],sx=o[5],sz=o[6])
    for k,x,y,z,r,a,b,t,q,v,f in P['people']:
        if ok(x,z):o=put(k,x,y,z,r);o['dye1']=a;o['dye2']=b;o['dye3']=t;o.scale=(q,q,q);LIVE.append((o,k,v,f,None,0,0))
    T=float(os.environ.get('TIME','0'));P['ways']=[dict(w,p=np.array(w['p'])) for w in P['ways']]
    for k,w,s,a,b,t,q,v,f,e in P['movers']:
        W_=P['ways'][w];(x,_,z),_=walks.place_at(W_,s+W_['v']*T)
        if ok(x,z,4):o=put(k);o['dye1']=a;o['dye2']=b;o['dye3']=t;o.scale=(q,q,q);LIVE.append((o,k,v,f,W_,s,e))
    moment(T)
    for k,x,y,z,r,s in P['green']:
        if (ok(x,z,6000) if k[0]=='F' else ok(x,z,25 if k[0]=='T' else 0)):o=put(k,x,y,z,r);o.scale=(s,s,s)
    for n,x,y,z,r in L['stream']:
        if ok(x,z,20):[put(k,x,y,z,r) for k in n]
    import glob
    for g in sorted(sum((glob.glob(W+f'/b/U_{q}.pkl') for q in('jong?','nam','far','bed?','water?','near','pud','ditch','lit*')),[])):
        k=os.path.basename(g)[:-4]
        put(k)
    print('objects',len(bpy.data.objects),flush=True)
REACH={'Plants':90,'People':110,'Market':75,'Trees':1500,'Compound walls':1100,'Bridges':700,'Woods':5000}
def wide(ex,ez,R,tx,tz): # everything in city.npz, farther out only what is large
    import json,mathutils as mu;Z=np.load(HERE+'/city.npz');A=Z['a'].astype(float);f=math.hypot(tx-ex,tz-ez);dye=json.loads(str(Z['dye']));at={}
    bf=touch.B+'../cy/box.json';box=json.load(open(bf)) if os.path.exists(bf) else {}
    box_={}
    def near(k,m): # is any part of this piece of ground within m metres?
        if k not in box:p=touch.load(k)[0];box[k]=[float(v) for v in(p[:,0].min(),p[:,2].min(),p[:,0].max(),p[:,2].max())]
        a,b,c,d=box[k];return math.hypot(max(a-ex,ex-c,0),max(b-ez,ez-d,0))<m
    def coarse(k,d): # the simpler copies made for the web version, in the distance
        if d<140 or k[:2] not in('C_','B_','Y_','Q_','W_','Z_','J_','S_','R_','U_') and k[:3] not in('Na_','Se_','Nb_','Oe_','Ga_','Wr_','Jh_','Tm_','Cu_','Ut_','Ny_','Sg_','Cg_','Sr_','Hk_','Lw_','Ne_'):return k
        q='H_'+k[2:].rstrip('x') if k[2:3]=='h' and 'y' not in k else k;e=('_2','_1') if q[:2]=='H_' else ('1',);
        if q[:4]=='H_h6':return 'H_h6_2'
        return next((q+v for v in(e if d>330 else e[-1:]) if os.path.exists(touch.B+q+v+'.pkl')),k)
    for g,k,o,n in json.loads(str(Z['index'])):
        j=at.get(k,0);at[k]=j+n if g=='People' else 0;a=A[o:o+n];r=R if g not in REACH else min(REACH[g],R*4 if g in('Trees','Woods') else R)
        if g=='Ground':
            if k[:3]=='C_g' and k[3:].isdigit():x0,z0=-3655+512*int(k[3:5]),-4651+512*int(k[5:7]);cx,cz,m=x0+256,z0+256,370;q=math.hypot(cx-ex,cz-ez);ok=q<m or ((cx-ex)*(tx-ex)+(cz-ez)*(tz-ez))/f/q>.35
            else:ok=k in('C_far','C_river') or near(k,float(os.environ.get('BANKS','900')) if k[:5] in('C_wat','C_ban') or k[:4]=='C_gb' else 400)
            if ok and k[:3]=='C_g' and k[3:].isdigit() and q>650: # far away only every eighth point
                if 'T' not in box_:v=np.load(touch.B+'../cy/terr.npz');box_['T']=v['T'];box_['v']=np.load(touch.B+'../cy/masks.npz')['v']/50.
                i=np.arange(int(k[3:5])*256,int(k[3:5])*256+257,8);j=np.arange(int(k[5:7])*256,int(k[5:7])*256+257,8);I,J=np.meshgrid(i,j);y=box_['T'][J,I].astype(float)-.6;gx,gz=np.gradient(y,16.)[1],np.gradient(y,16.)[0];p=np.c_[(I*2-3655.).ravel(),y.ravel(),(J*2-4651.).ravel()];b=(np.arange(32)[:,None]*33+np.arange(32)).ravel()
                bpy.context.scene.collection.objects.link(bpy.data.objects.new(k,mesh(k,p,np.c_[-gx.ravel(),np.ones(1089),-gz.ravel()],p[:,[0,2]]/2,np.c_[np.tile([.35,.6,.1,350.],(1089,1))],np.r_[np.c_[b,b+33,b+1],np.c_[b+1,b+33,b+34]],grow=box_['v'][J,I].ravel())))
            elif ok and not(k[:2]=='U_' and not near(k,R)):put(k)
            continue
        d=np.hypot(a[:,0]-ex,a[:,2]-ez);c=((a[:,0]-ex)*(tx-ex)+(a[:,2]-ez)*(tz-ez))/f/np.maximum(d,.1);w=np.where((d<r)&((d<30)|(c>.45)))[0]
        for i in w:
            x,y,z,q,ge,gs,sx,sy,sz=a[i];kk=coarse(k,d[i])
            if k[:3]=='C_h' and 'y' in k and d[i]>330:continue
            if kk[:2]=='H_' and k[:2]=='C_' and k[-1]=='x':sx=-sx
            b=put(kk,x,y,z,q,1,ge,gs);b.scale=(sx,sz,sy)
            if g=='People':e=dye[k][j+i];b['dye1'],b['dye2'],b['dye3']=e[:3],e[3:6],e[6:9]
    for P in(walks.together('plan','fairs','streets','yards'),): # those who walk
        Y=[dict(w,p=np.array(w['p'])) for w in P['ways']]
        for k,w,s,a,b,t,q,v,h,e in P['movers']:
            (x,_,z),_=walks.place_at(Y[w],s);d=math.hypot(x-ex,z-ez)
            if d<min(R,REACH.get('People',R)) and ((x-ex)*(tx-ex)+(z-ez)*(tz-ez))/f/max(d,.1)>.45:o=put(k);o['dye1']=a;o['dye2']=b;o['dye3']=t;o.scale=(q,q,q);LIVE.append((o,k,v,h,Y[w],s,e))
    moment(0.)
    json.dump(box,open(bf,'w'));print('objects',len(bpy.data.objects),'models',len(_C),flush=True)
def floor(R=30):
    g=np.array([[-R,0,-R],[R,0,-R],[R,0,R],[-R,0,R]],float);bpy.context.scene.collection.objects.link(bpy.data.objects.new('g',mesh('g',g,np.tile([0,1.,0],(4,1)),g[:,[0,2]]/2.4,np.c_[np.tile([.55,.5,.44],(4,1)),np.full(4,9)],np.array([[0,2,1],[0,3,2]]))))
if __name__=='__main__':
    out,w,h,spp=sys.argv[1],*map(int,sys.argv[2:5]);scene()
    if sys.argv[5][:4]=='city':v=[float(x) for x in sys.argv[6].split(',')];city(v[0],v[2],float(sys.argv[5][5:] or 60),v[3],v[5])
    elif sys.argv[5][:4]=='wide':v=[float(x) for x in sys.argv[6].split(',')];wide(v[0],v[2],float(sys.argv[5][5:] or 600),v[3],v[5])
    else:
        floor()
        for q in sys.argv[5].split(';'):q=q.split(',');put(q[0],*map(float,q[1:]))
    for i,v in enumerate(sys.argv[6:]):shoot(out.replace('.png',f'{i}.png') if len(sys.argv)>7 else out,w,h,spp,[float(x) for x in v.split(',')])
