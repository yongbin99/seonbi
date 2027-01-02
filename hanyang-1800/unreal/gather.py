"""Turns what city.sh wrote to $HANYANG_WORK/cy into the tables land.py and city.py read: python3 unreal/gather.py
terr.npz (ground heights, 2 m and 50 m apart, and twenty-nine pieces of finer ground along the rivers and round Uireung), gard.npy (who tends the ground, 4 m apart), plants.npy, hash.json (which models are the same, so that each is kept once)"""
import json,os,base64,hashlib,sys,pickle,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import touch
C=os.environ.get('HANYANG_WORK','work')+'/cy/'
raw=lambda t,k:np.frombuffer(base64.b64decode(t),k);text=lambda f:open(C+f+'.json').read()
def one(k):
    p,n,u,c,t=touch.load(k);h=lambda *a:hashlib.sha1(b''.join(np.round(np.asarray(x,float),3).tobytes() for x in a)).hexdigest()[:12];return k,len(t),h(p,np.asarray(t)),h(p,t,u,c)
if __name__=='__main__':
    np.save(C+'gard.npy',raw(text('gard'),np.uint8).reshape(2048,2048))
    T=np.concatenate([raw(text(f'terr-3655,{z},4097,{n},2'),np.int32).reshape(n,4097) for z,n in((-4651,1024),(-2603,1024),(-555,1024),(1493,1025))]).astype(np.float32)/100
    F=raw(text('terr-9005,-9001,501,361,50'),np.int32).reshape(361,501).astype(np.float32)/100;Q=[json.loads(text(f'terrB{i}')) for i in range(29)];np.savez_compressed(C+'terr.npz',T=T,F=F,at=[q['at'] for q in Q],**{f'B{i}':raw(q['h'],np.int32).reshape(q['at'][3],q['at'][2]).astype(np.float32)/100 for i,q in enumerate(Q)})
    P=np.concatenate([raw(json.loads(text(f'plants{j}'))['a'],np.float32).reshape(-1,7) for j in(-64,-32,0,32)]+[raw(json.loads(text('shrubs'))['a'],np.float32).reshape(-1,7)]);np.save(C+'plants.npy',P)
    used=sorted({n for l in json.loads(text('sites')).values() for q in l for n in q[0]})
    with Pool(3) as p:R=p.map(one,used,chunksize=8)
    json.dump(R,open(C+'hash.json','w'));print('ground',T.shape,'plants',len(P),'models',len(R),'different',len({r[3] for r in R}))
