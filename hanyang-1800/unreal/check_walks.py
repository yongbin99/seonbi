"""Walks the crowd of plan.json through time and measures: distance between walkers, to those who stand, to goods and walls; steepness and sharpness of the ways: python3 unreal/check_walks.py [fairs | streets]"""
import json,math,sys,os,numpy as np
from scipy.spatial import cKDTree
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import walks,plan
ALL=sys.argv[1:]==['streets'];FAIR=ALL or sys.argv[1:]==['fairs'];P=walks.together('fairs','streets') if ALL else json.load(open(HERE+('/fairs.json' if FAIR else '/plan.json')));W=[dict(w,p=np.array(w['p'])) for w in P['ways']];M=[m for m in P['movers'] if m[0] not in('A_load','A_sacks','A_rat','A_tack','P_rid0','P_rid1','P_min0','P_cou0')];R={'A_ox':.40,'A_pony':.36,'A_dog':.14}
def at(m,t):p,h=walks.place_at(W[m[1]],m[2]+W[m[1]]['v']*t,m[9]);return p[0],p[1],p[2],h
def discs(m,t): # a beast is long: three circles with its load, a person one
    x,y,z,h=at(m,t);k=m[0]
    return [(x+math.sin(h)*o,z+math.cos(h)*o,r) for o,r in ([(-.7,.45),(0,.72),(.9,.25)] if k in('A_ox','A_pony') else [(0,.42)] if k in('A_choh','A_gama','A_pyeong') else [(-.2,.13),(.25,.13)] if k=='A_dog' else [(0,.24),(-.42,.40)] if k in('P_por2','P_por3','P_por4') else [(0,.24),(-.42,.46)] if k=='P_por5' else [(0,.24)])]
S=np.array([(p[1],p[3]) for p in P['people']]);far=[];worst=[];st=[]
for t in np.linspace(0,1900,16 if ALL else 40):
    D=[(i,*d) for i,m in enumerate(M) for d in discs(m,t)];A=np.array(D);T=cKDTree(A[:,1:3])
    q=np.array(list(T.query_pairs(1.6)));q=q[A[q[:,0],0]!=A[q[:,1],0]];g=np.hypot(*(A[q[:,0],1:3]-A[q[:,1],1:3]).T)-A[q[:,0],3]-A[q[:,1],3];worst.append(g.min());j=int(g.argmin());far.append((float(g.min()),M[int(A[q[j,0],0])][0],M[int(A[q[j,1],0])][0],*A[q[j,0],1:3].round(1)));st.append((cKDTree(S).query(A[:,1:3])[0]-A[:,3]-.22))
print('gap between walkers: smallest %.2f m'%min(worst),sorted(far)[:4]);s=np.concatenate(st);print('gap to those who stand: smallest %.2f m, below 0: %.2f %%'%(s.min(),(s<0).mean()*100))
for i,w in enumerate(W[:999 if FAIR else 4]):
    p=w['p'];d=np.roll(p,-1,0)-p;h=np.unwrap(np.arctan2(d[:,0],d[:,2]));g=np.abs(d[:,1])/np.hypot(d[:,0],d[:,2]);b=np.abs(np.diff(h));st_=g.max()*100;b=b*.5/(w['l']/len(p));ALL and st_<22 and np.degrees(b.max())<50 or print('way %d: %.0f m, %.2f m/s, steepest %.0f %%, sharpest %.0f degrees in half a metre (%d places over 25)'%(i,w['l'],w['v'],g.max()*100,np.degrees(b.max()),int((np.degrees(b)>25).sum())),'at',p[int(b.argmax())].round(0).tolist())
O=[(o[1],o[3],o[4],*plan.foot(o[0][2:] if o[0][:2]=='M_' else o[0]),o[0]) for o in P['things'] if o[0][:4] in('M_d_','M_s_') or o[0][:3]=='M_x' and o[0] not in('M_x_plank','M_x_slab','M_x_brg')];B=[];USED={m[1] for m in P['movers']};H=np.concatenate([w['p'] for i,w in enumerate(W[:999 if FAIR else 4]) if i in USED]);TH=cKDTree(H[:,[0,2]])
for x,z,r,x0,x1,z0,z1,k in O:
    for q in(H[TH.query_ball_point((x,z),5)],):
        if len(q):
            a,b=q[:,0]-x,q[:,2]-z;c,s=math.cos(r),math.sin(r);u,v=a*c-b*s,a*s+b*c;e=np.hypot(np.maximum(np.maximum(x0-u,u-x1),0),np.maximum(np.maximum(z0-v,v-z1),0));B.append((float(e.min()),k,round(x),round(z)))
print('ways to goods: nearest',[(round(a,2),*b) for a,*b in sorted(B)[:5]])
H=H[:,[0,2]];wall=[]
for h in ([h for h in json.load(open(os.environ['HANYANG_WORK']+'/cy/houses.json')) if TH.query((h[1],h[3]))[0]<25] if FAIR else plan.L['houses']):
    f=plan.foot('H_'+h[0]+('_1' if FAIR and h[0]=='h6' else ''));q=H[TH.query_ball_point((h[1],h[3]),32)];
    if not len(q):continue
    f=[-f[1],-f[0],*f[2:]] if FAIR and h[5]<0 else f;a,b=q[:,0]-h[1],q[:,1]-h[3];c,s=math.cos(h[4]),math.sin(h[4]);u,v=a*c-b*s,a*s+b*c;wall.append(np.hypot(np.maximum(np.maximum(f[0]-u,u-f[1]),0),np.maximum(np.maximum(f[2]-v,v-f[3]),0)).min())
print('ways to houses: nearest %.2f m'%min(wall))
