import sys;sys.path.insert(0,'tools')
from peek import L
import re
seen=set()
for r in L('place')+L('infrastructure')+L('land_use'):
    n=r['n']
    if not n: continue
    if re.search(r'(터|址|유적|표석|집터|사적)(\W|$)|\bSite\b',n) and not re.search(r'놀이터|쉼터|센터|일터|장터|배움터|놀터|공터|전망터|샘터',n):
        c=r['g'].centroid;k=n
        if k in seen: continue
        seen.add(k);print(f"{n}|{c.x:.4f},{c.y:.4f}",end='; ')
