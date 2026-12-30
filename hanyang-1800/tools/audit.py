import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# reachability audit of walls and gates from colliders.json; writes plan crops with: python3 tools/audit.py [name x z size]...
import json,sys,numpy as np,cv2,math
S=WORK+'/';J=json.load(open(S+'colliders.json'));W=json.load(open(ROOT+'/jongno/data/world.json'))
X0,Z0,X1,Z1=-2350,-3150,2850,2500;P=.4;w,h=int((X1-X0)/P),int((Z1-Z0)/P);m=np.zeros((h,w),np.uint8)
def q(a,x=0,z=0,r=0):
    p=np.array(a,float).reshape(-1,2);c,s=math.cos(r),math.sin(r);return np.stack([(x+p[:,0]*c+p[:,1]*s-X0)/P,(z-p[:,0]*s+p[:,1]*c-Z0)/P],1)
def fill(p,v=255):cv2.fillConvexPoly(m,np.round(p*16).astype(np.int32),v,shift=4)
HT=[[np.array(k[1:]).reshape(-1,2) for k in t] for t in J['HT']]
for x,z,r,t in J['H']:
    if X0+40<x<X1-40 and Z0+40<z<Z1-40:
        for k in HT[t]:fill(q(k,x,z,r),120)
for k in J['R']:
    if X0<k[1]<X1 and Z0<k[2]<Z1:fill(q(k[1:]))
R=J['ring'];n=len(R)
for i in range(n):
    a,b=R[i],R[(i+1)%n]
    if not(a[2] or b[2]):cv2.line(m,(int((a[0]-X0)/P),int((a[1]-Z0)/P)),(int((b[0]-X0)/P),int((b[1]-Z0)/P)),200,8)
nl,lab,st,ce=cv2.connectedComponentsWithStats((m==0).astype(np.uint8),connectivity=4,ltype=cv2.CV_32S)
main=lab[int((30-Z0)/P),int((36-X0)/P)]
at=lambda x,z:(int((z-Z0)/P),int((x-X0)/P))
def L(o,lx,lz):c,s=math.cos(o['r']),math.sin(o['r']);return o['x']+lx*c+lz*s,o['z']-lx*s+lz*c
ins=lambda x,z:X0+5<x<X1-5 and Z0+5<z<Z1-5
bad=0
for o in J['G']:
    if o['l']!='gate' or not ins(o['x'],o['z']):continue
    d=o['d']/2;f=[]
    ok=any(all(m[at(*L(o,lx,lz))]==0 for lz in np.arange(-d-1.2,d+1.3,.2)) for lx in np.arange(-o['w']/2+.5,o['w']/2-.4,.2))
    if not ok:f.append('SHUT')
    for s,nm in((1,'front'),(-1,'back')):
        y=L(o,0,s*(d+2.5));
        if lab[at(*y)]!=main:f.append(nm+' sealed')
        far=[m[at(*L(o,lx,s*k))]!=0 for k in np.arange(d+1.6,d+9,.3) for lx in(0,)]
        if any(far):f.append(nm+' blocked %.0fm'%(d+1.6+.3*far.index(True)-d))
    fl=[any(m[at(*L(o,s*(o['w']/2+k),lz))]!=0 for k in(.6,1.2,2) for lz in np.arange(-d-.5,d+.6,.3)) for s in(-1,1)]
    if not all(fl):f.append('no wall '+'LR'[fl[0]]*1 if any(fl) else 'free-standing')
    if f:bad+=1;print('gate',o['n'],o['s'],int(o['x']),int(o['z']),'w%g nb%d'%(o['w'],o['nb']),'; '.join(f))
print('bad gates',bad)
G=[o for o in J['G'] if o['w']];seal=[]
for i in range(1,nl):
    A=st[i,4]*P*P
    if i!=main and A>25:
        x,z=X0+ce[i][0]*P,Z0+ce[i][1]*P;near=min(G,key=lambda o:math.hypot(o['x']-x,o['z']-z));seal.append((A,int(x),int(z),near['n'],int(math.hypot(near['x']-x,near['z']-z)),int(m[max(0,int(ce[i][1])-0),0])))
seal.sort(reverse=True);print('sealed areas',len(seal),'total m2',int(sum(s[0] for s in seal)));[print(' %7d m2 at %d,%d near %s (%dm)'%s[:5]) for s in seal[:45]]
def crop(name,x,z,s):
    k=6;a=at(x-s,z-s);b=at(x+s,z+s);c=m[a[0]:b[0],a[1]:b[1]];l=lab[a[0]:b[0],a[1]:b[1]];o=np.full(c.shape+(3,),255,np.uint8);o[(l!=main)&(c==0)]=(170,170,255);o[c==120]=(170,190,200);o[c==200]=(90,90,90);o[c==255]=(20,20,20);k=max(1,round(900/o.shape[0]));o=cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST)
    from PIL import Image,ImageDraw,ImageFont
    im=Image.fromarray(o[:,:,::-1]);D=ImageDraw.Draw(im);
    try:F=ImageFont.truetype(__import__('glob').glob('/usr/share/fonts/**/*CJK*',recursive=True)[0],15)
    except Exception:F=None
    T=lambda x_,z_:((x_-x+s)/P*k,(z_-z+s)/P*k)
    for g in G:
        if abs(g['x']-x)<s and abs(g['z']-z)<s:
            pts=[T(*L(g,sx*g['w']/2,sz*g['d']/2)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))];D.polygon(pts,outline=(220,60,30) if g['l']=='gate' else (40,90,200));p=T(*L(g,0,0));q_=T(*L(g,0,g['d']/2+3));D.line([p,q_],fill=(220,60,30) if g['l']=='gate' else (40,90,200),width=2);D.text(p,g['n'],fill=(0,110,0),font=F)
    im.save(S+name+'.png')
a=sys.argv[1:]
for i in range(0,len(a),4):crop(a[i],float(a[i+1]),float(a[i+2]),float(a[i+3]))
