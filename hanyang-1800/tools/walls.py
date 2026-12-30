# v2: repairs walls and gates. raw/world0.json + raw/houses0.json -> jongno/data/{world,houses}.json
# every palace/shrine gate is spliced into the wall it belongs to, loose wall ends are joined, office inner gates get
# cross walls, and conjectural palace halls get their own walled courts with a small gate (as drawn in the Donggwoldo).
import json,math,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));W=json.load(open(R+'/raw/world0.json'));H=json.load(open(R+'/raw/houses0.json'))
B=W['buildings'];hyp=math.hypot
def L(o,lx,lz):c,s=math.cos(o['r']),math.sin(o['r']);return(o['x']+lx*c+lz*s,o['z']-lx*s+lz*c)
def inv(o,x,z):c,s=math.cos(o['r']),math.sin(o['r']);dx,dz=x-o['x'],z-o['z'];return(dx*c-dz*s,dx*s+dz*c)
def fl(o,e=.05):return[L(o,-(o['w']/2-e),0),L(o,o['w']/2-e,0)]
def find(n,x=None,z=None):
    c=[b for b in B if b['n']==n or b['s']==n];return min(c,key=lambda b:hyp(b['x']-(x or b['x']),b['z']-(z or b['z'])))
# --- move the garrison office clear of the Gyeonghuigung wall; seat Sukjangmun between its two corridors
for b in B:
    if b['n'].startswith('훈련도감') and abs(b['x']+1032)<70:b['x']+=24
for d in W['dams']:
    if d['k']==1 and hyp(sum(d['p'][::2])/(len(d['p'])/2)+1032,sum(d['p'][1::2])/(len(d['p'])/2)+66)<14:d['p']=[v+24*(i%2==0) for i,v in enumerate(d['p'])]
for q in W['compounds']+W['places']:
    if q['id']=='hundo':q['x']+=24
b=find('경모궁 재실');b['x']-=9;b['z']+=1
g=find('숙장문');g['x'],g['z']=765.0,-962.5
P2=[];keep=[]
for i,d in enumerate(W['dams']):
    p=[tuple(d['p'][j:j+2]) for j in range(0,len(d['p']),2)]
    if d['k']!=2 or 56<=i<=64:keep.append(d);continue
    if i in(68,):continue        # untraceable 98 m modern enclosure without a gate
    P2.append(p)
def ln(p):return sum(hyp(a[0]-b[0],a[1]-b[1]) for a,b in zip(p,p[1:]))
# --- west wall of Changdeokgung is not surveyed between two runs: follow the palace zone edge
Z=W['zones']['CD'];zp=[tuple(Z[j:j+2]) for j in range(0,len(Z),2)]
def join(P,mx):
    while 1:
        best=None
        for i in range(len(P)):
            for j in range(i+1,len(P)):
                if P[i][0]==P[i][-1] or P[j][0]==P[j][-1]:continue
                for a in(0,-1):
                    for b in(0,-1):
                        d=hyp(P[i][a][0]-P[j][b][0],P[i][a][1]-P[j][b][1])
                        if d<mx and(best is None or d<best[0]):best=(d,i,j,a,b)
        if not best:return P
        _,i,j,a,b=best;x=P[i] if a==-1 else P[i][::-1];y=P[j] if b==0 else P[j][::-1];P=[q for k,q in enumerate(P) if k not in(i,j)]+[x+y]
def ends(x,z,mx=60):
    c=[(hyp(p[e][0]-x,p[e][1]-z),i,e) for i,p in enumerate(P2) if p[0]!=p[-1] for e in(0,-1)];return sorted(c)[:2]
# Honghwamun fills the gap between two surveyed runs
g=find('홍화문');(d1,i,a),(d2,j,b)=ends(g['x'],g['z']);x=P2[i] if a==-1 else P2[i][::-1];y=P2[j] if b==0 else P2[j][::-1];P2=[q for k,q in enumerate(P2) if k not in(i,j)]+[x+[(g['x'],g['z'])]+y]
P2=join(P2,47)
W0,W1=(507,-1537),(570,-955);k0=min(range(len(zp)),key=lambda k:hyp(zp[k][0]-W0[0],zp[k][1]-W0[1]));k1=min(range(len(zp)),key=lambda k:hyp(zp[k][0]-W1[0],zp[k][1]-W1[1]));n=len(zp)
r1=[zp[(k0+k)%n] for k in range((k1-k0)%n+1)];r2=[zp[(k0-k)%n] for k in range((k0-k1)%n+1)];r=min((r1,r2),key=ln)
print('west wall',[(int(a),int(b)) for a,b in r]);P2.append(r[1:-1] if len(r)>3 else r);P2=join(P2,75)
for p in P2:
    if p[0]!=p[-1] and hyp(p[0][0]-p[-1][0],p[0][1]-p[-1][1])<75 and ln(p)>800:p.append(p[0]);print('closed ring',int(ln(p)))
def splice(g):
    best=None
    for i,p in enumerate(P2):
        for j in range(len(p)-1):
            a,b=p[j],p[j+1];dx,dz=b[0]-a[0],b[1]-a[1];l=hyp(dx,dz) or 1;t=max(0,min(1,((g['x']-a[0])*dx+(g['z']-a[1])*dz)/l/l));q=(a[0]+dx*t,a[1]+dz*t);d=hyp(q[0]-g['x'],q[1]-g['z'])
            if best is None or d<best[0]:best=(d,i,j,t)
        for e in(0,-1):
            d=hyp(p[e][0]-g['x'],p[e][1]-g['z'])
            if p[0]!=p[-1] and d<best[0]:best=(d,i,0 if e==0 else len(p)-2,0. if e==0 else 1.)
    d,i,j,t=best;p=P2[i];R_=max(g['w']/2+3,d+g['w']*.35+2);closed=p[0]==p[-1];n=len(p)
    # dense resample then cut the run around the gate
    s=[];
    for a,b in zip(p,p[1:]):
        m=max(1,round(hyp(a[0]-b[0],a[1]-b[1])/1.0));s+=[(a[0]+(b[0]-a[0])*k/m,a[1]+(b[1]-a[1])*k/m,k==0) for k in range(m)]
    s.append((*p[-1],True));k0=min(range(len(s)),key=lambda k:hyp(s[k][0]-g['x'],s[k][1]-g['z']));lo=hi=k0;N=len(s)
    if closed:s=s[:-1];N=len(s);k0%=N;s=s[(k0+N//2)%N:]+s[:(k0+N//2)%N];k0=N-N//2;k0=min(range(N),key=lambda k:hyp(s[k][0]-g['x'],s[k][1]-g['z']));lo=hi=k0
    far=lambda q:hyp(q[0]-g['x'],q[1]-g['z'])>R_
    while lo>0 and not far(s[lo]):lo-=1
    while hi<N-1 and not far(s[hi]):hi+=1
    A,C=s[:lo+1],s[hi:];A[-1]=(*A[-1][:2],True);C[0]=(*C[0][:2],True);f=fl(g)
    if hyp(A[-1][0]-f[0][0],A[-1][1]-f[0][1])+hyp(C[0][0]-f[1][0],C[0][1]-f[1][1])>hyp(A[-1][0]-f[1][0],A[-1][1]-f[1][1])+hyp(C[0][0]-f[0][0],C[0][1]-f[0][1]):f=f[::-1]
    A=[q[:2] for q in A if q[2]];C=[q[:2] for q in C if q[2]]
    if closed and hyp(A[0][0]-C[-1][0],A[0][1]-C[-1][1])>.5:C.append(A[0])
    A.append(f[0]);C.insert(0,f[1]);P2[i:i+1]=[A,C];print('%s spliced, was %.1f m off'%(g['n'],d))
for n in('돈화문','금호문','단봉문','홍화문','월근문','선인문','집춘문','종묘 외대문','정전 남신문','영녕전 남신문','흥화문'):splice(find(n))
P2=[p for p in P2 if len(p)>1]
# opening in the ritual-storehouse court (재실) of Jongmyo
g=dict(n='재실 문',s='',x=0,z=0,w=3.2,d=1.8,r=0,nb=1,nd=1,h=2.5,b=.25,roof='gab',st='off',l='gate',c=1,y=None)
q=next(p for p in P2 if p[0]==p[-1] and ln(p)<140);a,b=max(zip(q,q[1:]),key=lambda e:hyp(e[0][0]-e[1][0],e[0][1]-e[1][1])*(1 if e[0][1]+e[1][1]>2*-440 else .2))
cx=sum(v[0] for v in q)/len(q);cz=sum(v[1] for v in q)/len(q);g['x'],g['z']=(a[0]+b[0])/2,(a[1]+b[1])/2;nx,nz=b[1]-a[1],a[0]-b[0]
if nx*(g['x']-cx)+nz*(g['z']-cz)<0:nx,nz=-nx,-nz
g['r']=round(math.atan2(nx,nz),4);B.append(g);splice(g)
walls=[dict(h=3.0,k=2,p=p) for p in P2]
def poly(o,m=0):return[L(o,sx*(o['w']/2+m),sz*(o['d']/2+m)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]
def segs(p,cl=True):return list(zip(p,p[1:]+(p[:1] if cl else [])))[:None if cl else -1] if cl else list(zip(p,p[1:]))
def ray(o,d,s,mx):
    (x,z),(a,b)=o,d;(x0,z0),(x1,z1)=s;ex,ez=x1-x0,z1-z0;D=a*ez-b*ex
    if abs(D)<1e-9:return None
    t=((x0-x)*ez-(z0-z)*ex)/D;u=((x0-x)*b-(z0-z)*a)/D
    return t if .02<t<mx and -.01<=u<=1.01 else None
def allsegs(skip=()):
    S=[]
    for b in B:
        if b not in skip:S+=segs(poly(b))
    for d in keep+walls+new:
        p=d['p'] if isinstance(d['p'][0],tuple) else [tuple(d['p'][j:j+2]) for j in range(0,len(d['p']),2)];S+=list(zip(p,p[1:]))
    return S
new=[]
def cross(g,mx,h):  # straight wall from each flank to the first thing it meets
    S=allsegs((g,))
    for s in(-1,1):
        o=L(g,s*(g['w']/2-.05),0);e=L(g,s*(g['w']/2+1),0);d=(e[0]-o[0],e[1]-o[1]);l=hyp(*d);d=(d[0]/l,d[1]/l);t=[v for q in S if(v:=ray(o,d,q,mx))]
        if t:t=min(t);new.append(dict(h=h,k=1,p=[o,(o[0]+d[0]*t,o[1]+d[1]*t)]))
        else:print('no hit',g['n'],s)
def near(g,mx,h,only=None): # flank to nearest corner of a neighbouring building or wall end
    for s in(-1,1):
        o=L(g,s*(g['w']/2-.05),0);c=[]
        for b in B:
            if b is g or b['l']=='gate' or(only and only not in b['n']):continue
            for p in poly(b,-.15):
                q=inv(g,*p)
                if s*q[0]>g['w']/2-1.2:c.append((hyp(p[0]-o[0],p[1]-o[1]),p))
        c=[q for q in c if q[0]<mx]
        if c:new.append(dict(h=h,k=2,p=[o,min(c)[1]]))
        else:print('no neighbour',g['n'],s)
for b in list(B):
    if b['n'].endswith(' 중문'):cross(b,60,2.3)
near(find('진선문'),34,3.2,'인정문');near(find('숙장문'),34,3.2,'인정문');near(find('자정문'),24,3,'행각')
for n in('신삼문','경모궁 내삼문','육상궁 삼문'):
    g=find(n);S=allsegs((g,));
    for s in(-1,1):
        o=L(g,s*(g['w']/2-.05),0);d=(math.cos(g['r'])*s,-math.sin(g['r'])*s);t=[v for q in S if(v:=ray(o,d,q,60))]
        if t and min(t)>.5:t=min(t);new.append(dict(h=2.6,k=2,p=[o,(o[0]+d[0]*t,o[1]+d[1]*t)]))
        elif not t:print('open flank',n,s)
# clipped hedges (chwibyeong) either side of Eosumun in the rear garden
g=find('어수문')
for s in(-1,1):new.append(dict(h=1.7,k=4,p=[L(g,s*(g['w']/2-.05),0),L(g,s*17,0)]))
# --- precincts whose entrance was only a gap get a gate hall that fills it
for d in keep:
    p=d['p'];a,b=p[:2],p[-2:];w=hyp(a[0]-b[0],a[1]-b[1])
    if d['k']==1 and len(p)>6 and 2.5<w<18:
        cx=sum(p[::2])/(len(p)/2);cz=sum(p[1::2])/(len(p)/2);x,z=(a[0]+b[0])/2,(a[1]+b[1])/2;nx,nz=b[1]-a[1],a[0]-b[0]
        if nx*(x-cx)+nz*(z-cz)<0:nx,nz=-nx,-nz
        if any(q['l']=='gate' and hyp(q['x']-x,q['z']-z)<6 for q in B):continue
        big=w>7;B.append(dict(n='삼문' if big else '협문',s='',x=round(x,2),z=round(z,2),w=round(w+.1,2),d=4 if big else 1.8,r=round(math.atan2(nx,nz),4),nb=3 if big else 1,nd=2 if big else 1,h=3.2 if big else 2.5,b=.4 if big else .25,roof='gab',st='red' if big else 'off',l='gate',c=1,y=None));print('gap gate',int(x),int(z),round(w,1))
# --- Seonggyungwan: the shrine court closed by Sinsammun, and the lecture court behind it with an east gate
def enclose(g,names,m,h,front=None,gate=None):
    P=[inv(g,*q) for n in names for b in B if b['n']==n and hyp(b['x']-g['x'],b['z']-g['z'])<190 for q in poly(b)];x0,x1=min(p[0] for p in P)-m,max(p[0] for p in P)+m;z0=min(p[1] for p in P)-m;z1=0 if front is None else front;return x0,x1,z0,z1
g=find('신삼문');x0,x1,z0,z1=enclose(g,('대성전','동무','서무'),3.5,2.8);hw=g['w']/2-.05
new.append(dict(h=2.8,k=2,p=[L(g,hw,0),L(g,x1,0),L(g,x1,z0),L(g,x0,z0),L(g,x0,0),L(g,-hw,0)]))
m=find('명륜당');X0,X1,Z0,_=enclose(m,('명륜당','동재','서재','존경각'),4,2.5);_,_,_,Z1=0,0,0,max(inv(m,*L(g,x,z0))[1] for x in(x0,x1));Z1=min(inv(m,*L(g,x,z0))[1] for x in(x0,x1))-.3
gz=(Z0*.35+Z1*.65);c=L(m,X1,gz);e=dict(n='향문',s='',x=round(c[0],2),z=round(c[1],2),w=4.2,d=2.6,r=round(m['r']+math.pi/2,4),nb=1,nd=1,h=2.8,b=.3,roof='gab',st='off',l='gate',c=1,y=None);B.append(e);f=sorted(fl(e),key=lambda q:-inv(m,*q)[1])
new.append(dict(h=2.4,k=1,p=[f[0],L(m,X1,Z1),L(m,X0,Z1),L(m,X0,Z0),L(m,X1,Z0),f[1]]))
# --- courts for the conjectural palace halls
from collections import defaultdict
def sat(P,Q):
    for A in(P,Q):
        for i in range(len(A)):
            ex,ez=A[(i+1)%len(A)][0]-A[i][0],A[(i+1)%len(A)][1]-A[i][1];a=[p[0]*ez-p[1]*ex for p in P];b=[p[0]*ez-p[1]*ex for p in Q]
            if max(a)<=min(b) or max(b)<=min(a):return False
    return True
obs=[poly(b,1.4) for b in B];lines=[]
for d in keep+walls+new:
    p=d['p'] if isinstance(d['p'][0],tuple) else [tuple(d['p'][j:j+2]) for j in range(0,len(d['p']),2)]
    for a,b in zip(p,p[1:]):
        l=hyp(b[0]-a[0],b[1]-a[1]) or 1;n=((b[1]-a[1])/l*.8,-(b[0]-a[0])/l*.8);lines.append([(a[0]+n[0],a[1]+n[1]),(b[0]+n[0],b[1]+n[1]),(b[0]-n[0],b[1]-n[1]),(a[0]-n[0],a[1]-n[1])])
water=[(b['x'],b['z'],16) for b in W['bridges']]
halls=[b for b in B if '추정' in b['n']];made=0;courts=[];W['courts']=[]
for k,b in enumerate(halls):
    me=B.index(b);done=False
    for side,back,front in((3.6,3.2,11),(3,2.6,9),(2.6,2.4,7.5),(2.2,2,6)):
        w=b['w']+2*side;z0=-b['d']/2-back;z1=b['d']/2+front;o=dict(x=0,z=0,w=w,d=z1-z0,r=b['r']);o['x'],o['z']=L(b,0,(z0+z1)/2);q=poly(o)
        if any(sat(q,p) for i,p in enumerate(obs) if i!=me) or any(sat(q,p) for p in lines):continue
        gx=((k*37)%7-3)/3*(w/2-3.2);gp=None
        for gx in(gx,-gx,0,w/2-2.6,2.6-w/2):
            ap=dict(r=b['r'],w=2.6,d=5);ap['x'],ap['z']=L(o,gx,o['d']/2+2.9);ap=poly(ap)
            if not any(sat(ap,p) for i,p in enumerate(obs) if i!=me) and not any(sat(ap,p) for p in lines):gp=L(o,gx,o['d']/2);break
        if not gp:continue
        lines.append(ap);B.append(dict(n='협문',s='',x=round(gp[0],2),z=round(gp[1],2),w=2.4,d=1.5,r=b['r'],nb=1,nd=1,h=2.35,b=.2,roof='gab',st='pal' if b['st']=='pal' else 'plain',l='gate',c=1,y=None))
        c=poly(o);new.append(dict(h=2.2,k=2 if b['st']=='pal' else 1,p=[L(o,gx-1.18,o['d']/2),c[3],c[0],c[1],c[2],L(o,gx+1.18,o['d']/2)]));obs.append(poly(o,1.2));W['courts'].append([round(o['x'],1),round(o['z'],1),round(w,1),round(o['d'],1),b['r'],round(b['d']/2+back,1),round(gx,1)]);made+=1;break
print('courts',made,'of',len(halls))
for d in walls+new:d['p']=[round(v,2) for q in d['p'] for v in q]
W['dams']=keep+walls+new
# --- drop houses that a moved or added wall would cut through
D=defaultdict(list)
for d in walls+new:
    p=d['p']
    for j in range(0,len(p)-2,2):
        l=hyp(p[j+2]-p[j],p[j+3]-p[j+1]);m=max(1,int(l/2))
        for k in range(m+1):x,z=p[j]+(p[j+2]-p[j])*k/m,p[j+1]+(p[j+3]-p[j+1])*k/m;D[int(x//32),int(z//32)].append((x,z))
HW=[(8.4,7.4),(12,11),(14,13),(14,14),(17,16),(20,20),(34,32),(9,8),(9,8),(13,9),(14,12),(13,10)];hd=[[1031.9-24 if 0 else -1008.3,-66.6,74,62,0]];out=[]
for h in H:
    x,z,r,t=h[0]/10,h[1]/10,h[2]/1000,h[3];o=dict(x=x,z=z,r=r);a,b=HW[t];bad=False
    for i in(-1,0,1):
        for j in(-1,0,1):
            for q in D.get((int(x//32)+i,int(z//32)+j),()):
                u=inv(o,*q)
                if abs(u[0])<a/2+.5 and abs(u[1])<b/2+.5:bad=True;break
    if abs(x+1008.3)<33+a/2 and abs(z+66.6)<30+b/2:bad=True
    if not bad:out.append(h)
def inside(p,x,z):
    c=False;n=len(p)
    for i in range(n):
        a,b=p[i],p[(i+1)%n]
        if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:c=not c
    return c
rings=[[tuple(d['p'][j:j+2]) for j in range(0,len(d['p']),2)] for d in new if len(d['p'])>10]
out=[h for h in out if not any(inside(r,h[0]/10,h[1]/10) for r in rings)]
print('houses',len(H),'->',len(out))
json.dump(W,open(R+'/jongno/data/world.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(out,open(R+'/jongno/data/houses.json','w'),separators=(',',':'))
