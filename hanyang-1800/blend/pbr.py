# outlines of the palace bracket sets (metres, x outward, y up; every tier is .17 high)
from lib import smoothpoly
import numpy as np
def tip(e,kind):
    H=.17;return [(e+.02,-.045),(e+.20,-.02),(e+.36,.07),(e+.47,.20),(e+.43,.215),(e+.32,.135),(e+.18,.12),(e+.06,H)] if kind==1 else [(e+.02,-.01),(e+.16,-.06),(e+.32,-.13),(e+.45,-.16),(e+.40,-.08),(e+.26,.03),(e+.14,.12),(e+.04,H)] if kind==2 else [(e+.02,.0),(e+.12,-.05),(e+.24,-.03),(e+.30,.06),(e+.24,.13),(e+.16,.11),(e+.10,H)]
def sal(L,I,kind):
    H=.17;return smoothpoly(tip(L,kind)+[(-I-.04,H),(-I-.10,.10),(-I-.02,.03),(-I+.12,-.02)],1)
def salout(L,kind): # half of the arm outside the wall; square end at x=0
    q=smoothpoly(tip(L,kind)+[(-.5,.17),(-.5,-.02)],1);q=q[q[:,0]>-.2];q=np.array(sorted(q.tolist(),key=lambda p:0)) if 0 else q;return np.r_[q[q[:,0]>0],[[0,.17],[0,-.02]]]
def salin(L): # the plainer half inside
    return np.array([(0,-.02),(L-.10,-.02),(L+.02,.03),(L+.08,.10),(L+.03,.17),(0,.17)])
SAL={k:sal(.6,.6,k) for k in(1,2,3)}
def CHAM(h): # lateral arm, half length h
    H=.17;return smoothpoly([(-h+.10,0),(h-.10,0),(h-.03,.035),(h,.09),(h,H),(-h,H),(-h,.09),(-h+.03,.035)],1)
