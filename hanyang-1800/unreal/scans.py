"""Scanned models (Poly Haven, CC0) brought into the kit: decimated, as parts that blend/market.py scatters, and their pictures for Unreal.
bl/bin/python unreal/scans.py <folder with one sub-folder per model; a plant's cut-out picture lies beside its .gltf as alpha.png>  -> $HANYANG_WORK/scan/<id>.pkl, unreal/Hanyang/Source/tex/{a,n,m}NN
A layer number NN of a scan is written as 200+NN in the kit, because 64 and up already have a meaning there."""
import bpy,os,sys,json,pickle,numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);W=os.environ.get('HANYANG_WORK',ROOT+'/work');SC=W+'/scan/';TX=HERE+'/Hanyang/Source/tex/'
# id: (layer, triangles of each copy, picture size)
USE=dict(food_pears_asian_01=(60,300,1024),food_apple_01=(61,260,512),food_pomegranate_01=(62,500,1024),food_ginger_01=(63,400,512),dry_branches_medium_01=(64,9000,1024),bark_debris_01=(65,5000,1024),wicker_basket_02=(66,7000,1024),wooden_bowl_01=(67,1400,512),street_rat=(68,4000,512),wicker_basket_01=(69,7000,1024),
  celandine_01=(70,0,1024),dandelion_01=(71,0,1024),grass_medium_01=(72,0,1024),grass_medium_02=(73,0,1024),nettle_plant=(74,0,1024),shrub_03=(75,0,1024),shrub_04=(76,0,1024),weed_plant_02=(77,0,1024),rock_moss_set_01=(79,3000,1024),fern_02=(80,0,1024),stone_01=(81,2500,1024),wooden_bowl_02=(82,1400,512))
if __name__=='__main__':
    src=sys.argv[1];os.makedirs(SC,exist_ok=True);os.makedirs(TX,exist_ok=True)
    for a,(lay,tri,px) in USE.items():
        if len(sys.argv)>2 and a not in sys.argv[2:]:continue
        bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{src}/{a}/{a}.gltf');out=[]
        for o in sorted((o for o in bpy.data.objects if o.type=='MESH'),key=lambda o:o.name):
            bpy.context.view_layer.objects.active=o;n0=sum(len(p.vertices)-2 for p in o.data.polygons)
            if tri and n0>tri:d=o.modifiers.new('d','DECIMATE');d.ratio=tri/n0
            e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();me.calc_loop_triangles();M=np.array(o.matrix_world);nv=len(me.vertices);v=np.empty(nv*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T;v=v-(v.max(0)+v.min(0))/2*[1,1,0]
            nl=len(me.loops);li=np.empty(nl,int);me.loops.foreach_get('vertex_index',li);nn=np.array([x.vector[:] for x in me.corner_normals])@np.linalg.inv(M[:3,:3]);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;uv=np.empty(nl*2);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);t=np.array([x.loops[:] for x in me.loop_triangles])
            mi=np.array([x.material_index for x in me.loop_triangles]);key=np.round(np.c_[li,nn*50,uv*4096]).astype(np.int64);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();p=v[li[ix]][:,[0,2,1]]*[1,1,-1];n=nn[ix][:,[0,2,1]]*[1,1,-1];u=uv[ix]*[1,-1]+[0,1];c=np.ones((len(ix),4));c[:,3]=200+lay
            out.append((o.name,(p,n,u,c,inv[t]),[m.name for m in o.data.materials],mi));print(a,o.name,n0,'->',len(t),'size',(p.max(0)-p.min(0)).round(3),[m.name for m in o.data.materials],flush=True)
        pickle.dump(out,open(SC+a+'.pkl','wb'));T=f'{src}/{a}/textures/';F=os.listdir(T);pick=lambda *k:next((T+f for f in F if any(q in f.lower() for q in k)),None)
        j=json.load(open(f'{src}/{a}/{a}.gltf'));im=[i['uri'] for i in j['images']];mt=j['materials'][0];g=lambda q:f"{src}/{a}/"+im[j['textures'][q['index']]['source']] if q else None;pb=mt['pbrMetallicRoughness'];C,N,A=g(pb.get('baseColorTexture')),g(mt.get('normalTexture')),g(pb.get('metallicRoughnessTexture'));cut=f'{src}/{a}/alpha.png';mask=os.path.exists(cut)
        print('  ',len(j['materials']),'materials',[os.path.basename(x or '-') for x in(C,N,A)],'cut out' if mask else '')
        q=Image.open(C).convert('RGB').resize((px,px),Image.LANCZOS)
        if mask:k=np.array(Image.open(cut)).astype(float);k=k[...,0] if k.ndim>2 else k;q.putalpha(Image.fromarray((k/(257 if k.max()>255 else 1)).astype(np.uint8)).resize((px,px),Image.LANCZOS))
        q.save(TX+f'a{lay}.png');z=np.array(Image.open(N).convert('RGB').resize((px,px),Image.LANCZOS));z[...,1]=255-z[...,1];Image.fromarray(z).save(TX+f'n{lay}.jpg',quality=94,subsampling=0)
        r=np.array(Image.open(A).convert('RGB').resize((px,px),Image.LANCZOS));Image.fromarray(np.stack([r[...,1],np.full_like(r[...,1],255),r[...,0]],-1)).save(TX+f'm{lay}.png')
