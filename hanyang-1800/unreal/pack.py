"""Packs unreal/Hanyang for the PC, as zips of at most 400 MB each, into $HANYANG_WORK/pkg.
python3 unreal/pack.py            the complete set: Hanyang-complete-1-of-N.zip ...
python3 unreal/pack.py NAME       only what changed since the last package: Hanyang-NAME-update.zip (or -1-of-N)
What was sent last is kept in $HANYANG_WORK/pkg/sent.json; it is brought up to date each time."""
import os,sys,json,zlib,zipfile
from concurrent.futures import ProcessPoolExecutor as X
HERE=os.path.dirname(os.path.abspath(__file__));R=HERE+'/Hanyang/';O=os.environ.get('HANYANG_WORK',os.path.dirname(HERE)+'/work')+'/pkg/';LIM=392*2**20
TEXT="""HANYANG ABOUT 1800, for Unreal Engine 5.9

You need Windows, an RTX card with 8 GB or more, 32 GB of memory and about 60 GB of free disk space (an estimate).

1. Close the Unreal editor.
2. Extract every part into C:\\Hanyang, in any order, and let files be replaced. Windows suggests a new folder named after each zip: change that to C:\\Hanyang, so that Hanyang.uproject lies directly in that folder. What was imported before stays; only what is new or changed is imported again.
3. Open Hanyang.uproject, choose Tools > Execute Python Script and pick Content/Python/build_city.py. The first run imports about 2,400 models and can take hours. If it stops, run it again: it goes on where it left off.
4. When the log says "Hanyang: the city is ready", use the cameras in the folder Views to jump between places.

If it runs too slowly, type r.ScreenPercentage 60 in the console.
"""
def files():
    L=[json.load(open(R+'Source/'+f)) for f in('city.json','layout.json')];F=[]
    for d,_,fs in os.walk(R):
        if not any(a in d for a in('__pycache__','/Saved','Source/mesh')):F+=[os.path.relpath(os.path.join(d,f),R) for f in fs]
    return F+[f'Source/mesh/{k}.glb' for k in sorted(set(L[0]['mesh'])|set(L[1]['mesh']))]
def size(f):
    c=zlib.compressobj(6,zlib.DEFLATED,-15);n=crc=0
    with open(R+f,'rb') as h:
        while b:=h.read(1<<22):n+=len(c.compress(b));crc=zlib.crc32(b,crc)
    return n+len(c.flush()),crc,os.path.getsize(R+f)
def part(a):
    o,fs,I=a
    with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        z.writestr('README.txt',TEXT.replace('\n','\r\n'))
        for f in fs:z.write(R+f,f)
    with zipfile.ZipFile(o) as z:bad=z.testzip() or [f for f in fs if z.getinfo(f).CRC!=I[f][1]]
    return os.path.basename(o),f'{os.path.getsize(o)/2**20:.1f} MB',len(fs),'files','DAMAGED' if bad else 'good'
if __name__=='__main__':
    os.makedirs(O,exist_ok=True);new=sys.argv[1:];old=json.load(open(O+'sent.json')) if new and os.path.exists(O+'sent.json') else {}
    with X(4) as q:
        F=files();I=dict(zip(F,q.map(size,F,chunksize=20)));P=[f for f in F if old.get(f)!=list(I[f][1:])];n=max(1,-(-sum(I[f][0] for f in P)//int(LIM*.97)));G=[[] for _ in range(n)];w=[0]*n
        for f in sorted(P,key=lambda f:-I[f][0]):i=w.index(min(w));G[i].append(f);w[i]+=I[f][0]
        name='Hanyang-'+(new[0]+'-update' if new else 'complete');ends=['.zip'] if n==1 else [f'-{i+1}-of-{n}.zip' for i in range(n)];print(len(P),'of',len(F),'files,',n,'zips',flush=True)
        for r in q.map(part,[(O+name+e,sorted(g),{f:I[f] for f in g}) for e,g in zip(ends,G) if g]):print(*r,flush=True)
    json.dump({f:v[1:] for f,v in I.items()},open(O+'sent.json','w'))
