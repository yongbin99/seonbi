"""Who walks inside the yards of the offices, and which plots the streets must leave free: python3 unreal/yards.py  (after city.sh and gather.py, before city.py) -> unreal/yards.json
The rounds are those of the page (jongno/js/jun.js, gwa.js, don.js, dna.js, nac.js, seo.js, nob.js, oes.js, han.js, wro.js, jah.js, tem.js). walks.together() reads the plots from here: goods and people of the streets that would stand inside a yard are left out, and a way that cuts into one turns back before it.
Also written: taken.npz, the square metres the areas from Namchon on need for themselves; the goods that came to the road to the west; the decks of its bridges."""
import json,math,os,re,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);sys.path.insert(0,os.path.dirname(HERE)+'/blend');PI=math.pi
def plots(): # x, z, turn and the four edges of each plot, as the page has them
    o=[]
    for f in('jungchon','gwana'):
        s=open(HERE+f'/../jongno/js/{f}.js').read();P=dict(re.findall(r"(\w):\[([^\]]*)\]",re.search(r'export const PLOT=(\{.*?\});',s).group(1)))
        for k,x,z,r in re.findall(r"(\w):fr\(([^,]+),([^,]+),([^)]+)\)",re.search(r'export const F=(\{.*?\});',s).group(1)):
            m=re.fullmatch(r'(-?)PI(?:/(\d))?',r);r=(-1 if m[1] else 1)*PI/int(m[2] or 1) if m else float(r);o.append([float(x),float(z),round(r,5),*[float(v) for v in P[k].split(',')]])
    return o+json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/now.json'))['plots'] # the later ones have more corners: each as a list of points
def brooks(): # the brooks that came with the rebuilt areas: the streets were filled without them. Points and half widths
    n=len(json.load(open(HERE+'/../jongno/data/world.json'))['streams']);o=[]
    for s in json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/now.json'))['streams'][n:]:p=np.array(s['p']).reshape(-1,2);o.append(np.c_[p,np.broadcast_to(np.array(s['w'],float)/2,len(p))].round(2).tolist())
    return o
def over(): # the bridges over them
    b=np.concatenate([np.array(r)[:,:2] for r in brooks()]);cy=os.environ.get('HANYANG_WORK','work')+'/cy/';return [[round(q[0],1),round(q[1],1)] for q in [(v[0],v[2]) for v in json.load(open(cy+'dams.json'))['b']]+[(v[0],v[1]) for v in json.load(open(cy+'west.json'))['deck']] if np.hypot(*(b-[q[0],q[1]]).T).min()<6]
KIND=dict(runner=['run0'],porter=['por1','por3','por4','por5'],officialw=['ofw0'],woman=['wom4','wom1','wom2','wom3'],studentw=['yang1','stw0'],yangban=['yang0','yang1'],watergirl=['wom2'],courtlady=['wom0'],boy=['boy0','boy1'],monk=['mon0'],monkh=['moh0'],nun=['nun0'],novice=['nov0'],farmer=['por0','por1','por2'],commoner=['por0','cle1'],hand=['por0'],servant=['por0','cle1'],peddler=['por3','por5'],elder=['yang2'],merchant=['yang1'],eunuch=['ofw0'],lady=['wom0'],girl=['wom2'],uinyeo=['wom0'])
PART={**dict.fromkeys(('wgun','qsol','jvsol'),['spe0']),**dict.fromkeys(('wnaj','wchwi','wsil','wmabu','jvserv','zkeep'),['run0']),**dict.fromkeys(('hggaek','hgson','bman','whwal3','zban3'),['yang2']),**dict.fromkeys(('wtong',),['boy0']),**dict.fromkeys(('wari',),['cle0','cle1']),**dict.fromkeys(('hgjim','wjim','jvwood'),['por1','por2','por3'])} # by the part they play in the page, where it is known
COAT=[(1.7,1.35,1.1),(.36,.38,.42),(3.1,3.1,3.05),(2.5,2.3,1.95)];HERD=[-1,0,-1,1,2,-1,0,3,-1,1,0,2,-1] # -1 bay, chestnut, black, grey, dun
if __name__=='__main__':
    import plan,walks
    J=json.load(open(os.environ.get('HANYANG_WORK','work')+'/cy/people.json'));g=np.random.default_rng(1809);W=[];M=[];pick=lambda l:[float(v) for v in l[g.integers(len(l))]]
    from scipy.spatial import cKDTree;still=np.array([(a[1],a[3]) for a in J['A']]);near=cKDTree(still)
    def round_(p): # a round bends about those who stand or sit beside it
        for k in range(24):
            d,j=near.query(p[:,[0,2]]);b=d<.53
            if not b.any():break
            e=p[b][:,[0,2]]-still[j[b]];t=np.roll(p,-1,0)[b][:,[0,2]]-np.roll(p,1,0)[b][:,[0,2]];e=np.where(d[b,None]<.02,np.c_[t[:,1],-t[:,0]],e);p[np.ix_(b,[0,2])]+=e/np.maximum(np.hypot(*e.T),1e-6)[:,None]*(.55-d[b])[:,None]
            if k<16:c=np.convolve(np.r_[b[-4:],b,b[:4]],np.ones(9),'valid')>0;q=(np.roll(p,1,0)+2*p+np.roll(p,-1,0))/4;p[c]=q[c]
        return p
    def even(p):q=np.r_[p,p[:1]];l=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,[0,2]],axis=0).T))];n=max(24,round(l[-1]/.5));u=np.arange(n)*l[-1]/n;return np.stack([np.interp(u,l,q[:,i]) for i in range(3)],1)
    def way(p,v): # even steps of half a metre
        p=round_(even(np.array(p,float)));q=np.r_[p,p[:1]];l=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,[0,2]],axis=0).T))];n=max(24,round(l[-1]/.5));u=np.arange(n)*l[-1]/n;r=np.stack([np.interp(u,l,q[:,i]) for i in range(3)],1);y=r[:,1].copy()
        for k in range(3):y=np.maximum((np.roll(y,1)+2*y+np.roll(y,-1))/4,r[:,1]-.02)
        r[:,1]=y;W.append(dict(v=v,l=round(float(l[-1]),3),p=r.round(3).tolist()));return len(W)-1,float(l[-1])
    def who(n,w,s,v,a,b,t,z=1.,ph=0.,off=0.):M.append(['A_'+n if n in walks.STRIDE and n in('pony','tack') else 'P_'+n,w,round(s,2),a,b,t,z,round(v/(walks.STRIDE[n]*z),4),round(ph,3),off])
    march=[q for q in J['R'] if q['a']=='wro' and q['v']==.86];lord=next(q for q in march if q['dy']['k']=='wgamsa') # the governor's people go in ranks on one way, and he is carried in an open chair, as the ministers are
    for q in J['R']:
        if q in march:continue
        w3=PART.get((q['dy'] or {}).get('k')) or KIND[q['k']];n=w3[g.integers(len(w3))] if q['a'] not in('jun','gwa','don','dna') else KIND[q['k']][0];v=round((1.24 if n=='run0' else .84 if n[:3] in('wom','nov') else .9 if n[:3] in('mon','moh') else .74 if n=='nun0' else 1.0)*float(g.uniform(.95,1.05)),2);w,l=way(q['p'],v);side=0.
        if q['a']=='tem' and l>200 and (q['p'][0][0]>4600 or q['p'][0][2]>2000): # the paths at the two nunneries are shared: all take the same time for a round, so that nobody overtakes
            T=270 if q['p'][0][2]>2000 else 700 if l<680 else 860;side=.45 if l<500 and T==700 else 0.;v=round(l/T if not side else v,3);W[w]['v']=v
        z3='yang' if n[:4]=='yang' else n[:3];t=plan.SKN.get(z3);t=[float(x) for x in t[g.integers(3)]] if t is not None else [1,.97,.93]
        a=(q['dy'] or {}).get('a') if n=='ofw0' else None;who(n,w,q['d'],v,a or pick(plan.DA['off'] if n=='ofw0' else plan.DA.get(z3,[(1,1,1)])),pick(plan.DB.get(z3,[(1,1,1)])),t,round(float(g.normal(1,.025)),3),float(g.random()),side)
    v=.95;w,l=way(lord['p'],v);Y=dict(W[w],p=np.array(W[w]['p']));s0=lord['d']/lord['l']*l
    for n,o in(('A_pyeong',0),('P_cou0',0),('P_bea0',2.18),('P_bea1',1.32),('P_bea0',-1.32),('P_bea1',-2.18),('P_lea0',-3.3)):M.append([n,w,round((s0+o)%l,2),[1,1,1],[1,1,1],[1,1,1],1.,round(v/walks.STRIDE[n[2:]],4),.965,0.])
    for q in march:
        if q is lord:continue
        d=((q['d']/q['l']-lord['d']/lord['l']+.5)%1-.5)*l;i=int(q['d']/q['l']*len(q['p']))%len(q['p']);x,_,z_=q['p'][i];p,h=walks.place_at(Y,s0+d);o=(x-p[0])*math.cos(h)-(z_-p[2])*math.sin(h);o=min(max(o,-1.15),1.15);o=round(o if abs(o)>.3 else 0.,2);k=q['dy']['k'];c=q['dy'].get('a') if k in('wbi','winsin','wchwi') else None
        d+=2.1 if d>1 else -1.9 if d<-1.6 else 0;n={'winsin':'ofw0','wbi':'ofw0','wsar':'run0'}.get(k) or PART[k][0];t=plan.SKN.get(n[:3]);t=[float(x) for x in t[g.integers(3)]] if t is not None else [1,.97,.93];who(n,w,(s0+d)%l,v,c or pick(plan.DA.get(n[:3],[(1,1,1)])),[1,1,1],t,round(float(g.normal(1,.02)),3),float(g.random()),o)
    R=[m for m in M if m[1]==w]
    for a in R: # two in the same place go side by side
        for b in R:
            if a is not b and a[0][2:5] not in('pye','cou') and b[0][2:5] not in('pye','cou') and abs(a[2]-b[2])<.5 and abs(a[9]-b[9])<.5:a[9],b[9]=-.45,.45
    for h in J['H']: # horses led round, each by a groom half a length ahead at its left shoulder
        w,l=way([[x,y,z] for x,z,y in h['p']],h['v'])
        for i in range(h['n']):
            s=(i*l/h['n']+.4*math.sin(i*5.3))%l;ph=float(g.random());j=HERD[i%13];c=[1,1,1] if j<0 else list(COAT[j]);z=round(float(g.uniform(.95,1.03)),3)
            for n in('pony','tack'):who(n,w,s,h['v'],c if n=='pony' else [1,1,1],[1,1,1],[1,1,1],z,ph)
            who('gro0',w,(s+1.5)%l,h['v'],pick(plan.DA['gro']),[1,1,1],[float(x) for x in plan.SKN['gro'][g.integers(3)]],round(float(g.normal(1,.03)),3),float(g.random()),.42)
    CY=os.environ.get('HANYANG_WORK','work')+'/cy/';import base64,land;b=np.zeros(8192*8192,bool);b[np.frombuffer(base64.b64decode(json.load(open(CY+'taken.json')) if open(CY+'taken.json').read(1)=='"' else open(CY+'taken.json').read()),np.uint32)]=True;np.savez_compressed(HERE+'/taken.npz',b=np.packbits(b));E=json.load(open(CY+'west.json'));T=[]
    for k,x,z,r in E['goods']:h=lambda a,b_:float(land.height(x+a,z+b_));T.append(['M_'+k,x,round(h(0,0),3),z,r,round((h(.8,0)-h(-.8,0))/1.6,4),round((h(0,.8)-h(0,-.8))/1.6,4)])
    import moved;T,n=moved.clear(T,W+(FS:=walks.together('streets'))['ways'],.25);print('goods by the road to the west',len(T),'in the way',n)
    json.dump(dict(plots=plots(),brooks=brooks(),over=over(),deck=E['deck'],things=T,ways=W,movers=M),open(HERE+'/yards.json','w'),separators=(',',':'));print('plots',len(plots()),'ways',len(W),'movers',len(M))
