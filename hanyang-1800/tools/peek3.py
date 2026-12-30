import sys;sys.path.insert(0,'tools')
from peek import L
import re
H=re.compile(r'(전|문|당|각|루|정|헌|합|재|묘|궁|단|청|고|방|누|사|관|대)$')
for r in L('building'):
    n=r['n']
    if n and H.search(n) and len(n)<=6 and r['g'].area*88300*111000<2500:
        c=r['g'].centroid;x,y=c.x,c.y
        zones={'CD':(126.988,37.577,126.9975,37.5865),'JM':(126.991,37.572,126.997,37.577),'GB':(126.973,37.5755,126.9785,37.585),'GH':(126.965,37.569,126.970,37.5735),'SG':(126.994,37.584,126.999,37.590),'DS':(126.973,37.564,126.977,37.568),'E':(127.005,37.56,127.02,37.58),'SJ':(126.966,37.574,126.970,37.578),'CG':(126.971,37.583,126.9745,37.586)}
        for z,(a,b,c1,d) in zones.items():
            if a<x<c1 and b<y<d:
                q=r['g'].minimum_rotated_rectangle.exterior.coords
                import math
                e=[(math.hypot((q[i+1][0]-q[i][0])*88300,(q[i+1][1]-q[i][1])*111000),math.degrees(math.atan2((q[i+1][1]-q[i][1])*111000,(q[i+1][0]-q[i][0])*88300))) for i in (0,1)]
                e.sort(reverse=True)
                print(f"{z} {n} {x:.5f},{y:.5f} {e[0][0]:.0f}x{e[1][0]:.0f}@{e[0][1]%180:.0f}",end='; ');break
