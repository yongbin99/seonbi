"""Models, surfaces and layout of the Jongno crossing for Unreal Engine: python3 unreal/export.py 0/2 ... 1/2, then without a part
Reads the models in $HANYANG_WORK/b (made by blend/make.py), unreal/layout.json, unreal/plan.json, unreal/views.json and jongno/tex. Writes unreal/Hanyang/Source/: glb files, pictures, layout.json.
The whole city: python3 unreal/export.py city 0/8 ... city 7/8 (only what is new or changed is written), then python3 unreal/export.py city -> Source/city.json and city.bin.
Tint (up to 8 times the picture's colour) is stored as sqrt(c/8) in the second and third UV set, because importers change vertex colours in different ways."""
import json,os,pickle,re,struct,sys,numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT+'/blend')
B=os.environ.get('HANYANG_WORK',ROOT+'/work')+'/b/';OUT=HERE+'/Hanyang/Source/';TEX=ROOT+'/jongno/tex/'
os.makedirs(OUT+'mesh',exist_ok=True);os.makedirs(OUT+'tex',exist_ok=True)
L=json.load(open(HERE+'/layout.json'))
import touch,motion,walks

def glb(name,p,n,u,c,t,mv=None,grow=None): # mv: where each point finds its movement in the sheet v00, and how far that reaches (fourth UV set and the second half of the third)
    f=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);A=np.linalg.norm(f,axis=1);w=(f*n[t].sum(1)).sum(1)<0;t=np.where(w[:,None],t[:,::-1],t)[A>1e-10]
    lay=np.floor(c[:,3]).astype(int);lay=np.where(lay>=200,lay-200,np.where(lay>=64,lay-64,lay));tl=lay[t[:,0]]
    n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);bad=~(np.abs(np.linalg.norm(n,axis=1)-1)<.01);n[bad]=[0,1,0]
    p=np.round(p*8192)/8192;n=np.round(n*1024)/1024;u=np.round(u*8192)/8192
    if name[:3]=='C_g':p[:,1]=np.round(p[:,1]*128)/128;n=np.round(n*96)/96;c=c.copy();c[:,:3]=(np.round(np.sqrt(np.clip(c[:,:3],0,8)/8)*48)/48)**2*8;grow=np.round(grow*24)/24 # plain numbers pack better
    tint=np.sqrt(np.clip(c[:,:3],0,8)/8);tint=np.round(tint*2048)/2048;blob=[];off=0;views=[];acc=[];prim=[];mats=[]
    def put(a,typ,target,mm=False):
        nonlocal off
        comp=5125 if a.dtype==np.uint32 else 5126;b=a.tobytes();views.append(dict(buffer=0,byteOffset=off,byteLength=len(b),target=target));q=dict(bufferView=len(views)-1,componentType=comp,count=len(a),type=typ)
        if mm:q.update(min=[float(v) for v in a.min(0)],max=[float(v) for v in a.max(0)])
        acc.append(q);blob.append(b);off+=len(b);return len(acc)-1
    for l in np.unique(tl):
        tt=t[tl==l];ids,inv=np.unique(tt.ravel(),return_inverse=True);f32=np.float32;uu=u[ids]
        if l<16:uu=uu-np.floor(uu.min(0))
        prim.append(dict(attributes=dict(POSITION=put(p[ids].astype(f32),'VEC3',34962,True),NORMAL=put(n[ids].astype(f32),'VEC3',34962),TEXCOORD_0=put(uu.astype(f32),'VEC2',34962),TEXCOORD_1=put(tint[ids][:,:2].astype(f32),'VEC2',34962),
            TEXCOORD_2=put(np.c_[tint[ids][:,2],np.full(len(ids),mv[1] if mv else 0.) if grow is None else grow[ids]].astype(f32),'VEC2',34962),**(dict(TEXCOORD_3=put(mv[0][ids].astype(f32),'VEC2',34962)) if mv else {})),indices=put(inv.astype(np.uint32),'SCALAR',34963),material=len(mats)));mats.append(dict(name=f'L{l:02d}',doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.9)))
    j=dict(asset=dict(version='2.0',generator='hanyang-1800'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0,name=name)],meshes=[dict(name=name,primitives=prim)],materials=mats,buffers=[dict(byteLength=off)],bufferViews=views,accessors=acc)
    s=json.dumps(j,separators=(',',':')).encode();s+=b' '*(-len(s)%4);d=b''.join(blob)
    with open(OUT+f'mesh/{name}.glb','wb') as o:o.write(struct.pack('<III',0x46546C67,2,28+len(s)+len(d))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(d),0x004E4942)+d)
    print(f'{name:10s} {len(t):8d} triangles {(28+len(s)+len(d))/2**20:6.1f} MB  surfaces {[int(x) for x in np.unique(tl)]}')
GR=r'U_(jong\d|nam|bed\d|water\d|near|far|pud|ditch|lit\d+|fair\d+)\.pkl' # made by ground.py and plan.py
def slots(k): # surfaces of a finished model
    with open(OUT+f'mesh/{k}.glb','rb') as f:f.seek(12);n=struct.unpack('<I',f.read(4))[0];f.seek(20);return [int(m['name'][1:]) for m in json.loads(f.read(n))['materials']]
def pictures(h):return {f:h('tex/'+f) for f in sorted(f for f in os.listdir(OUT+'tex') if re.fullmatch(r'[anmv]\d{2,3}\.(png|jpg)',f))}
def city(part):
    import hashlib
    Z=np.load(HERE+'/city.npz');I=json.loads(str(Z['index']));use=sorted({k for _,k,_,_ in I}|{o[0] for o in walks.together('plan','fairs','streets','yards')['movers']});age=os.path.getmtime
    if part:
        a,b=map(int,part.split('/'));T=max(age(HERE+'/touch.py'),0);d=0
        for k in use[a::b]:
            o=OUT+f'mesh/{name(k)}.glb'
            if os.path.exists(o) and age(o)>max(age(B+k+'.pkl'),T,age(HERE+'/motion.json') if os.path.exists(B+k+'.mov.npz') else 0):continue # what moves also carries its rows in the sheet
            m=touch.load(k);glb(name(k),*m[:4],np.asarray(m[4]).astype(np.int64),motion.uv(k) if os.path.exists(B+k+'.mov.npz') else None,touch.grown(k) if k[:2]=='C_' else None);d+=1
        print('written',d);return
    h=lambda f:hashlib.sha1(open(OUT+f,'rb').read()).hexdigest()[:12];miss=[k for k in use if not os.path.exists(OUT+f'mesh/{name(k)}.glb')]
    if miss:sys.exit('run the parts first, missing: '+' '.join(miss[:20]))
    P=walks.together('plan','fairs','streets','yards');mv=sorted({name(k) for k in use if os.path.exists(B+k+'.mov.npz')}|{o[0] for o in P['movers']});dye=json.loads(str(Z['dye']));names=sorted({name(k) for k in use}|set(mv)|{'marker'});import land
    V=[[n,x,float(land.height(x,z))+a,z,tx,float(land.height(tx,tz))+b,tz] for n,x,a,z,tx,b,tz in json.load(open(HERE+'/views_city.json'))]+[v for v in json.load(open(HERE+'/views.json')) if v[0]=='Start']
    Z['a'].astype('<f4').tofile(OUT+'city.bin')
    json.dump(dict(mesh={k:h(f'mesh/{k}.glb') for k in names},tex=pictures(h),ground=sorted(name(k) for k in use if k[:2]=='C_' and k[2] in 'gpbwfr' and k[:4] not in('C_br',) or re.fullmatch(GR[:-5],k)),index=[[g,name(k),o,n] for g,k,o,n in I],dye={name(k):v for k,v in dye.items()},moving=mv,shells=sorted({l for k in mv for l in slots(k)}),ways=P['ways'],movers=P['movers'],views=V),open(OUT+'city.json','w'),separators=(',',':'));print('city: models',len(names),'copies',len(Z['a']),'%.1f GB'%(sum(os.path.getsize(OUT+f'mesh/{k}.glb') for k in names)/2**30))
def name(k):return k[2:] if k[:2]=='M_' else k
if __name__=='__main__':
    if sys.argv[1:2]==['city']:city(sys.argv[2] if len(sys.argv)>2 else None);sys.exit()
    import hashlib
    P=json.load(open(HERE+'/plan.json'));grounds=sorted(f[:-4] for f in os.listdir(B) if re.fullmatch(GR,f) and f[:6]!='U_fair')
    use=sorted({k for s in L['sites']+L['stream'] for k in s[0]}|{o[0] for q in('things','people','movers','green') for o in P[q]}|{('H_%s' if h[0]!='h6' else 'H_%s_1')%h[0] for h in L['houses']}|set(grounds))
    part=[int(v) for v in sys.argv[1].split('/')] if len(sys.argv)>1 else [0,1] # 0/3 1/3 2/3: a third of the models each; run without a part last for the lists
    if len(sys.argv)<2 or part[0]==0:
        # a box of 1 x 2 x 3 m from the origin: the import script reads from it how the importer turned the axes
        m=__import__('lib').Mesh();m.box(0,0,0,1,2,3,(4,'#808080'),b=0);glb('marker',*m.arrays())
    if len(sys.argv)>1:
        for k in use[part[0]::part[1]]:
            m=touch.load(k);glb(name(k),*m[:4],np.asarray(m[4]).astype(np.int64),motion.uv(k) if os.path.exists(B+k+'.mov.npz') else None)
        sys.exit()
    # surfaces: 16 kinds; colour, relief (green points down, as Unreal expects), roughness + paint mask
    mis=Image.open(TEX+'h_mis.jpg').convert('RGB');w=mis.width//4
    for i in range(16):
        f,j=divmod(i,4)
        for k in 'an':
            s=Image.open(TEX+f'sharp/{k}{f}.jpg').convert('RGB');h=s.width//2;s.crop(((j%2)*h,(j>>1)*h,(j%2+1)*h,((j>>1)+1)*h)).save(OUT+f'tex/{k}{i:02d}.jpg',quality=95,subsampling=0)
        mis.crop(((i%4)*w,(i//4)*w,(i%4+1)*w,(i//4+1)*w)).save(OUT+f'tex/m{i:02d}.png')
    Image.open(TEX+'art.jpg').save(OUT+'tex/a40.png');Image.open(TEX+'h_art.jpg').crop((0,0,2048,3010)).save(OUT+'tex/a42.png');Image.open(TEX+'h_art.jpg').crop((0,touch.SHEET2,2048,3456)).save(OUT+'tex/a43.png') # the boards from Namchon on: a second sheet, so that what was sent before stays as it is
    have=sorted(f[:-4] for f in os.listdir(OUT+'mesh'));want=[name(k) for k in use]+['marker'];miss=[k for k in want if k not in have]
    if miss:sys.exit('run the parts first, missing: '+' '.join(miss))
    h=lambda f:hashlib.sha1(open(OUT+f,'rb').read()).hexdigest()[:12]
    moving=sorted(name(k) for k in use if os.path.exists(B+k+'.mov.npz'));shells=sorted({l for k in moving for l in slots(k)})
    built=[(x,z) for n,x,y,z,r in L['sites'] if n[0] in('shop','shop_s','house','bell')]
    houses=[[('H_%s' if q[0]!='h6' else 'H_%s_1')%q[0],*q[1:6]] for q in L['houses'] if not any(np.hypot(q[1]-a,q[3]-b)<1 for a,b in built)]
    json.dump(dict(mesh={k:h(f'mesh/{k}.glb') for k in sorted(set(want))},tex=pictures(h),ground=grounds,sites=L['sites'],stream=L['stream'],houses=houses,things=[[name(o[0])]+o[1:] for o in P['things']],people=P['people'],moving=moving,shells=shells,ways=P['ways'],movers=P['movers'],green=[[name(o[0])]+o[1:] for o in P['green']],views=json.load(open(HERE+'/views.json'))),open(OUT+'layout.json','w'),separators=(',',':'))
    try:want+=list(json.load(open(OUT+'city.json'))['mesh'])
    except OSError:pass
    old=[k for k in have if k not in want]
    if old:print('no longer used:',len(old),*old[:12])
    print('total %.0f MB'%(sum(os.path.getsize(os.path.join(d,f)) for d,_,fs in os.walk(OUT) for f in fs)/2**20))
