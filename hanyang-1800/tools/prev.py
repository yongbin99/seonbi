import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
import sys;from costume import *
# preview: python3 tools/prev.py name=expr ... writes jongno/_prev.json
def dump(L,f='jongno/_prev.json'):
    out=[]
    for M,off in L:
        for p in M.p:out.append(dict(v=(p['v']+off).round(4).ravel().tolist(),n=p['n'].round(3).ravel().tolist(),u=p['u'].round(4).ravel().tolist(),t=p['t'].ravel().tolist(),c=p['c'].round(3).ravel().tolist(),a=p['a'].round(3).tolist(),mat=p['mat'],slot=p['slot'],rough=p['rough']))
    json.dump(out,open(ROOT+'/'+f,'w'))
