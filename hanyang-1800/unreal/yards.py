"""Who walks inside the yards of the offices, and which plots the streets must leave free: python3 unreal/yards.py  (after city.sh and gather.py, before city.py) -> unreal/yards.json
The rounds are those of the page (jongno/js/jun.js, gwa.js, don.js, dna.js). walks.together() reads the plots from here: goods and people of the streets that would stand inside a yard are left out, and a way that cuts into one turns back before it."""
import json,math,os,re,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);sys.path.insert(0,os.path.dirname(HERE)+'/blend');PI=math.pi
def plots(): # x, z, turn and the four edges of each plot, as the page has them
    o=[]
    for f in('jungchon','gwana'):
        s=open(HERE+f'/../jongno/js/{f}.js').read();P=dict(re.findall(r"(\w):\[([^\]]*)\]",re.search(r'export const PLOT=(\{.*?\});',s).group(1)))
        for k,x,z,r in re.findall(r"(\w):fr\(([^,]+),([^,]+),([^)]+)\)",re.search(r'export const F=(\{.*?\});',s).group(1)):
            m=re.fullmatch(r'(-?)PI(?:/(\d))?',r);r=(-1 if m[1] else 1)*PI/int(m[2] or 1) if m else float(r);o.append([float(x),float(z),round(r,5),*[float(v) for v in P[k].split(',')]])
    return o+json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/now.json'))['plots'] # those in the east have more corners: each as a list of points
def brooks(): # the brooks that came with the rebuilt areas: the streets were filled without them. Points and half widths
    n=len(json.load(open(HERE+'/../jongno/data/world.json'))['streams']);o=[]
    for s in json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/now.json'))['streams'][n:]:p=np.array(s['p']).reshape(-1,2);o.append(np.c_[p,np.broadcast_to(np.array(s['w'],float)/2,len(p))].round(2).tolist())
    return o
def over(): # the bridges over them
    b=np.concatenate([np.array(r)[:,:2] for r in brooks()]);return [[round(q[0],1),round(q[2],1)] for q in json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/dams.json'))['b'] if np.hypot(*(b-[q[0],q[2]]).T).min()<6]
KIND=dict(runner='run0',porter='por1',officialw='ofw0',woman='wom4',studentw='yang1');COAT=[(1.7,1.35,1.1),(.36,.38,.42),(3.1,3.1,3.05),(2.5,2.3,1.95)];HERD=[-1,0,-1,1,2,-1,0,3,-1,1,0,2,-1] # -1 bay, chestnut, black, grey, dun
if __name__=='__main__':
    import plan,walks
    J=json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/people.json'));g=np.random.default_rng(1809);W=[];M=[];pick=lambda l:[float(v) for v in l[g.integers(len(l))]]
    def way(p,v): # even steps of half a metre
        p=np.array(p,float);q=np.r_[p,p[:1]];l=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,[0,2]],axis=0).T))];n=max(24,round(l[-1]/.5));u=np.arange(n)*l[-1]/n;r=np.stack([np.interp(u,l,q[:,i]) for i in range(3)],1);y=r[:,1].copy()
        for k in range(3):y=np.maximum((np.roll(y,1)+2*y+np.roll(y,-1))/4,r[:,1]-.02)
        r[:,1]=y;W.append(dict(v=v,l=round(float(l[-1]),3),p=r.round(3).tolist()));return len(W)-1,float(l[-1])
    def who(n,w,s,v,a,b,t,z=1.,ph=0.,off=0.):M.append(['A_'+n if n in walks.STRIDE and n in('pony','tack') else 'P_'+n,w,round(s,2),a,b,t,z,round(v/(walks.STRIDE[n]*z),4),round(ph,3),off])
    for q in J['R']:
        n=KIND[q['k']];v=round((1.24 if n=='run0' else .84 if n[:3]=='wom' else 1.0)*float(g.uniform(.95,1.05)),2);w,l=way(q['p'],v);t=plan.SKN.get(n[:3]);t=[float(x) for x in t[g.integers(3)]] if t is not None else [1,.97,.93]
        a=pick(plan.DA['off'] if n=='ofw0' else plan.DA.get(n[:3],[(1,1,1)]));who(n,w,q['d'],v,a,pick(plan.DB.get(n[:3],[(1,1,1)])),t,round(float(g.normal(1,.025)),3),float(g.random()))
    for h in J['H']: # horses led round, each by a groom half a length ahead at its left shoulder
        w,l=way([[x,y,z] for x,z,y in h['p']],h['v'])
        for i in range(h['n']):
            s=(i*l/h['n']+.4*math.sin(i*5.3))%l;ph=float(g.random());j=HERD[i%13];c=[1,1,1] if j<0 else list(COAT[j]);z=round(float(g.uniform(.95,1.03)),3)
            for n in('pony','tack'):who(n,w,s,h['v'],c if n=='pony' else [1,1,1],[1,1,1],[1,1,1],z,ph)
            who('gro0',w,(s+1.5)%l,h['v'],pick(plan.DA['gro']),[1,1,1],[float(x) for x in plan.SKN['gro'][g.integers(3)]],round(float(g.normal(1,.03)),3),float(g.random()),.42)
    json.dump(dict(plots=plots(),brooks=brooks(),over=over(),ways=W,movers=M),open(HERE+'/yards.json','w'),separators=(',',':'));print('plots',len(plots()),'ways',len(W),'movers',len(M))
