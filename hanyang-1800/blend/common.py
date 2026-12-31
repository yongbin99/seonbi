import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work')
# common.py: finds the walls, ranges, gates and stores that several districts have in exactly the same form (each under its own name) and writes blend/common.json: name -> the name under which it is kept.
# Models that one district borrows from another (BOR in export.py) belong to it too. export.py leaves them out of the districts and puts each of them once into jongno/data/com.png; the page (open() in js/jong.js) joins them again.
# To run again after a change to such a model; then export.py and pack.py for com and for the districts in AREAS.
import pickle,glob,sys,hashlib,collections,json,re,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,ROOT+'/blend');B=WORK+'/b/'
def mark(p):
    m=pickle.load(open(p,'rb'));nm=_o.path.basename(p)[:-4]
    if isinstance(m,tuple):return None
    h=hashlib.md5();P=list(m.arrays())+[np.array(m.col).ravel(),np.array(m.fl).ravel(),np.array(m.lamps).ravel()]
    for q in m.inst:h.update(str(q[0]).encode());P+=[*q[1],*q[2:5]]
    for x in P:h.update(np.round(np.asarray(x,float),4).tobytes()+b'|')
    return nm,h.hexdigest(),len(glob.glob(B+nm+'@*.L.npy'))
def main():
    from export import AREAS,BOR
    L=[p for k in AREAS.values() for p in glob.glob(B+k+'*.pkl')];lent={n for v in BOR.values() for n in v};L+=[B+n+'.pkl' for n in lent if B+n+'.pkl' not in L and _o.path.exists(B+n+'.pkl')]
    with ProcessPoolExecutor(4) as ex:R=[r for r in ex.map(mark,sorted(L),chunksize=6) if r]
    G=collections.defaultdict(list)
    for n,h,k in R:
        if not re.match('[KO]_gw',n):G[h].append((n,k)) # these two take their light in another way (export.py)
    C={};J=ROOT+'/blend/common.json';OLD=json.load(open(J)) if _o.path.exists(J) else {}
    for v in G.values():
        if len({n.split('_')[0] for n,_ in v})<2 and not any(n in lent for n,_ in v):continue
        c=min(v,key=lambda q:(OLD.get(q[0])!=q[0],-q[1],q[0].startswith('B_'),q[0]))[0] # the name it had before is kept where that will do, so that finished districts stay as they are
        for n,_ in v:C[n]=c
    json.dump(dict(sorted(C.items())),open(ROOT+'/blend/common.json','w'),indent=0,separators=(',',':'));print(len(C),'names,',len(set(C.values())),'models')
if __name__=='__main__':main()
