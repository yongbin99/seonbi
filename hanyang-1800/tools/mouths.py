import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# trims brooks that overshoot the river they join, and closes the stray channel mask beyond the far bank (run once on raw/*_pre)
import json,math,numpy as np;from PIL import Image
R=ROOT+'/';w=json.load(open(R+'raw/world_pre.json'));S=w['streams'];x0,z0=w['x0'],w['z0'];pts=[[(s['p'][i],s['p'][i+1]) for i in range(0,len(s['p']),2)] for s in S]
def near(si,x,z): # signed distance to the channel edge of stream si, and its bed
    P=pts[si];best=(1e9,0)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];dx,dz=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz or 1)));d=math.hypot(x-a[0]-dx*t,z-a[1]-dz*t)-S[si]['w'][i]/2
        if d<best[0]:best=(d,i)
    return best
rem=[]
for si,s in enumerate(S):
    P=pts[si]
    if len(P)<8:continue
    for sj in range(len(S)):
        if sj==si or max(S[sj]['w'])<=s['w'][-1]:continue
        tail=range(max(1,len(P)-22),len(P));D=[(i,near(sj,*P[i])[0]) for i in tail];ins=[i for i,d in D if d<-.3*S[sj]['w'][0]]
        if min(d for _,d in D)<6:print(si,s['n'],'->',sj,S[sj]['n'],[round(d,1) for _,d in D][-12:],'cut',ins[:1],'of',len(P))
        if ins and ins[0]+1<len(P):
            k=ins[0]+1;rem+=[(q,s['w'][-1]/2+2) for q in P[k-1:]];s['p']=s['p'][:k*2];s['g']=s['g'][:k];s['w']=s['w'][:k];pts[si]=P[:k];P=pts[si]
im=Image.open(R+'raw/splat2_pre.jpg');a=np.asarray(im).copy();n=0
for (x,z),r in rem:
    for t in range(-6,7):
        for u in range(-6,7):
            i=int((x-x0)/2)+t;j=int((z-z0)/2)+u;X=x0+i*2+1;Z=z0+j*2+1
            if math.hypot(X-x,Z-z)<=r+3 and all(near(q,X,Z)[0]>1.2 for q in range(len(S)) if abs(pts[q][-1][0]-X)<1e5):a[j,i,1]=0;n+=1
print('mask cells closed',n,'files',im.info.get('dpi'));Image.fromarray(a).save(R+'jongno/data/splat2.jpg',quality=94,subsampling=0);json.dump(w,open(R+'jongno/data/world.json','w'),separators=(',',':'),ensure_ascii=False)
