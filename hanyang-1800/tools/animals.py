# ox and pony: blended capsules -> smooth mesh, with leg/neck/tail bones; writes beasts.pkl for export_people.py
import sys,os,pickle,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from skimage.measure import marching_cubes
from build_people import C1
from mh import normals
from cloth import ao,smooth
def sdf(P,caps):
    D=[]
    for a,b,ra,rb,sx,_ in caps:
        a=np.array(a,float);b=np.array(b,float);s=np.array([sx,1,1]);p=P/s;q=a/s;d=(b-a)/s;t=np.clip(((p-q)@d)/(d@d+1e-9),0,1);D.append(np.linalg.norm(p-q-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t))
    return np.array(D)
def smin(D,k):
    r=D[0]
    for d in D[1:]:h=np.clip(.5+.5*(r-d)/k,0,1);r=r*(1-h)+d*h-k*h*(1-h)
    return r
def beast(ox):
    H=1.30 if ox else 1.20;w=.17 if ox else .14;C=[]
    A=lambda a,b,ra,rb,sx,bone:C.append((a,b,ra,rb,sx,bone))
    if ox:
        A((0,.92,-.62),(0,.90,.42),.335,.33,.80,0);A((0,1.00,-.72),(0,1.05,-.30),.25,.26,.82,0);A((0,.98,.42),(0,1.10,.62),.31,.24,.72,0);A((0,1.10,.60),(0,1.17,1.02),.22,.155,.68,3);A((0,.86,.60),(0,.96,.98),.15,.09,.35,3)
        A((0,1.21,1.05),(0,1.03,1.40),.135,.082,.82,4);A((0,1.03,1.38),(0,1.01,1.46),.082,.070,1.1,4)
        for q in(-1,1):A((q*.10,1.24,1.03),(q*.24,1.22,1.00),.035,.018,1,4)
    else:
        A((0,.86,-.52),(0,.85,.38),.265,.255,.84,0);A((0,.93,-.62),(0,.95,-.30),.225,.215,.86,0);A((0,.90,.38),(0,1.02,.52),.245,.20,.74,0);A((0,1.03,.52),(0,1.36,.86),.185,.105,.62,3)
        A((0,1.38,.88),(0,1.14,1.20),.105,.058,.78,4);A((0,1.14,1.19),(0,1.10,1.25),.060,.052,1.05,4);A((0,1.33,.90),(0,1.22,.98),.10,.08,.7,4)
        for q in(-1,1):A((q*.045,1.44,.86),(q*.06,1.53,.87),.026,.008,1,4)
    nB=len(C);f=1.0 if ox else .92;z0,z1=(.50,-.72) if ox else (.44,-.62)
    J=np.zeros((21,3));J[0]=(0,H*.75,0);J[3]=(0,1.05*f,z0+.1);J[4]=C[5][0] if ox else C[4][0];J[20]=(0,1.10*f,z1-.22)
    for q,up,lo in((1,7,9),(-1,8,10)):
        x=q*w;A((x*.85,.86*f,z0),(x,.52*f,z0+.03),.15*f if ox else .125,.075*f,.75,up);A((x,.52*f,z0+.03),(x,.12*f,z0+.02),.062*f,.046*f,1,lo);A((x,.12*f,z0+.02),(x,.03,z0+.06),.050*f,.062*f,1,lo);J[up]=(x,.86*f,z0);J[lo]=(x,.52*f,z0+.03)
    for q,up,lo in((1,13,15),(-1,14,16)):
        x=q*w;A((x*.85,.88*f,z1+.08),(x,.55*f,z1+.0),.19*f,.085*f,.72,up);A((x,.55*f,z1),(x,.46*f,z1-.10),.080*f,.060*f,.9,lo);A((x,.46*f,z1-.10),(x,.12*f,z1-.03),.058*f,.045*f,1,lo);A((x,.12*f,z1-.03),(x,.03,z1+.02),.050*f,.062*f,1,lo);J[up]=(x,.88*f,z1+.06);J[lo]=(x,.50*f,z1-.06)
    A((0,1.13*f,z1-.20),(0,.98*f,z1-.31),.035,.028,1,20);A((0,.98*f,z1-.31),(0,.52*f,z1-.33),.022,.020 if ox else .035,1,20)
    s=.020;x=np.arange(-.48,.48,s);y=np.arange(-.06,1.62,s);z=np.arange(-1.12,1.62,s);G=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1);D=sdf(G,C);F=smin(D,.055);F=np.maximum(F,-(G[...,1]-.0))
    v,t,_,_=marching_cubes(F,0,spacing=(s,)*3);v+=[x[0],y[0],z[0]];t=t[:,::-1] if (normals(v,t)*(v-v.mean(0))).sum()<0 else t;v=smooth(v,t,3)
    D=sdf(v,C);W=np.zeros((len(v),21));e=np.exp(-np.maximum(D,0)/.022)
    for i,c in enumerate(C):W[:,c[5]]+=e[i]
    up=np.clip((v[:,1]-.80*f)/.22,0,1);
    for b in(7,8,13,14):W[:,0]+=W[:,b]*up;W[:,b]*=1-up
    W/=W.sum(1,keepdims=True);a=ao(v,t,6,.5)
    base=np.array([.50,.27,.12]) if ox else np.array([.30,.17,.095]);low=np.clip((.55-v[:,1])/.4,0,1);c=base*(1.0+.15*np.sin(v[:,2:3]*7+v[:,1:2]*5));bel=np.clip((.75-v[:,1])/.2,0,1)*(v[:,1]>.55);c=c*(1+.25*bel[:,None])
    if not ox:c=c*(1-.55*low[:,None])
    hoof=v[:,1]<.075;c[hoof]=(.07,.06,.055);mz=v[:,2]>(1.40 if ox else 1.19);c[mz]=c[mz]*.35+np.array([.10,.075,.06]);tl=(W[:,20]>.6)&(v[:,1]<.70);c[tl]*=.25
    P=[dict(v=v,t=t,u=np.c_[v[:,2]+v[:,0],v[:,1]],n=normals(v,t),c=np.clip(c,0,1),a=a,mat='hide',slot=0,W=W,rough=.8,keep=0)]
    def rigid(v,t,col,bone,mat='plain',rough=.5):W=np.zeros((len(v),21));W[:,bone]=1;P.append(dict(v=v,t=t,u=v[:,:2]*1.,n=normals(v,t),c=np.tile(np.array(col,float),(len(v),1)),a=np.ones(len(v)),mat=mat,slot=0,W=W,rough=rough,keep=1))
    from people import tube
    hd=np.array(J[4])
    for q in(-1,1):
        th=np.linspace(0,PI2,11);ez=(q*(.108 if ox else .078),1.17 if ox else 1.335,1.17 if ox else .975);u,vv=np.meshgrid(np.linspace(0,2*np.pi,11),np.linspace(0,np.pi,7));E=np.stack([np.sin(vv)*np.cos(u),np.cos(vv),np.sin(vv)*np.sin(u)],-1).reshape(-1,3)*.019+ez;tt=np.array([z for j in range(6) for i in range(10) for z in((j*11+i,(j+1)*11+i,(j+1)*11+i+1),(j*11+i,(j+1)*11+i+1,j*11+i+1))]);tt=tt if (normals(E,tt)*(E-ez)).sum()>0 else tt[:,::-1];rigid(E,tt,(.03,.02,.018),4,rough=.15)
        if ox:
            v_,t_,_=tube([(q*.075,1.31,1.04),(q*.15,1.34,1.05),(q*.22,1.41,1.08),(q*.225,1.49,1.12)],[.030,.027,.018,.004],8);rigid(v_,t_,(.62,.55,.44),4,rough=.45)
    if ox: # nose ring and halter
        a=np.linspace(0,2*np.pi,13);v_,t_,_=tube(np.c_[np.sin(a)*.045,.995+np.cos(a)*.045,1.475+np.cos(a)*.02],.006,6);rigid(v_,t_,(.42,.28,.15),4);v_,t_,_=tube([(.0,1.03,1.47),(.12,1.10,1.25),(.15,1.24,1.02),(.0,1.36,.98),(-.15,1.24,1.02),(-.12,1.10,1.25),(0,1.03,1.47)],.008,5);rigid(v_,t_,(.45,.34,.20),4)
    else: # mane as overlapping tufts, bridle
        rg=np.random.default_rng(3)
        for i in range(34):
            f=i/33;p=np.array([0,1.17+f*.31,.50+f*.36]);sd=1 if i%3 else -1;v_,t_,_=tube([p,p+[sd*.055,.0,-.01],p+[sd*.095,-.09-.03*rg.random(),-.01],p+[sd*.10,-.17-.05*rg.random(),.0]],[.020,.022,.017,.003],5);rigid(v_,t_,np.array([.05,.04,.035])*rg.uniform(.7,1.4),3 if f<.85 else 4,rough=.55)
        for i in range(5):v_,t_,_=tube([(0,1.50,.87),(.012*(i-2),1.49,.94),(.018*(i-2),1.38,1.02)],[.016,.018,.004],5);rigid(v_,t_,(.05,.04,.035),4)
        v_,t_,_=tube([(.0,1.235,1.165),(.066,1.18,1.12),(.075,1.30,.93),(.0,1.47,.86),(-.075,1.30,.93),(-.066,1.18,1.12),(0,1.235,1.165)],.008,5);rigid(v_,t_,(.40,.09,.07),4)
    return P,J
PI2=2*math.pi
if __name__=='__main__':
    o={'ox':beast(1),'pony':beast(0)};pickle.dump(o,open(C1.replace('people','beasts'),'wb'));print({k:sum(len(p['t']) for p in v[0]) for k,v in o.items()})
    import json
    from prev import dump
    class M:pass
    a,b=M(),M();a.p=o['ox'][0];b.p=o['pony'][0]
    for p in a.p+b.p:
        if p['mat']=='hide':p['mat']='cloth'
    dump([(a,np.array([-.7,0,0])),(b,np.array([.9,0,0]))])
