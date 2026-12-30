import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# trodden earth of the crossroads: 100 x 75 m, x -32..68, z -18..57 -> site tex/h_gn.jpg (relief), tex/h_gm.jpg (r stony, g light, b damp)
import numpy as np,cv2,sys
W,H=4096,3072;X0,Z0=-32.,-18.;PX=W/100.;rg=np.random.default_rng(8)
px=lambda x,z:((x-X0)*PX,(z-Z0)*PX)
def nz(f,seed,o=4):
    r=np.random.default_rng(seed);out=np.zeros((H,W),np.float32);a=1
    for k in range(o):n=max(2,int(f*2**k));m=max(2,int(n*H/W));g=r.standard_normal((m+3,n+3)).astype(np.float32);out+=a*cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);a*=.5
    return out/1.15
z=(np.arange(H)[:,None]+.5)/PX+Z0;x=(np.arange(W)[None]+.5)/PX+X0;h=nz(30,1,5)*.008+nz(260,2,3)*.0022
jong=np.clip(1-np.abs(z+5.7)/9.5,0,1)*np.ones_like(x);nam=np.clip(1-np.abs(x-(-z*.105))/8.5,0,1)*(z>-2);traf=np.clip(np.maximum(jong,nam)*1.5,0,1).astype(np.float32)
rut=np.zeros((H,W),np.float32);rim=np.zeros_like(rut)
def track(P,off,w=.10,a=1.):
    d=np.gradient(P,axis=0);n=np.c_[-d[:,1],d[:,0]];n/=np.linalg.norm(n,axis=1,keepdims=True)
    for s in(-1,1):q=P+n*s*off;q=np.c_[px(q[:,0],q[:,1])].astype(np.float32) if 0 else np.stack(px(q[:,0],q[:,1]),1);t=np.zeros_like(rut);cv2.polylines(t,[np.round(q*16).astype(np.int32)],False,1.,max(1,int(w*PX)),cv2.LINE_AA,4);r=np.zeros_like(rut);cv2.polylines(r,[np.round(q*16).astype(np.int32)],False,1.,int(w*2.6*PX),cv2.LINE_AA,4);np.maximum(rut,t*a,out=rut);np.maximum(rim,r*a,out=rim)
for k in range(9):
    t=np.linspace(-34,70,90);zc=-5.7+rg.uniform(-5,5);P=np.c_[t,zc+.7*np.sin(t*.05+rg.random()*6)+.32*np.sin(t*.33+rg.random()*6)];track(P,.68,rg.uniform(.07,.11),rg.uniform(.35,1.))
for k in range(5):t=np.linspace(-2,60,60);c=rg.uniform(-4,4);track(np.c_[-t*.105+c+.4*np.sin(t*.09+k),t],.68,.09,rg.uniform(.3,.9))
for k in range(4): # turning carts
    a=np.linspace(0,PI/2 if (PI:=np.pi) else 0,30);R=rg.uniform(7,11);s=1 if k%2 else -1;track(np.c_[-1+s*R*(1-np.cos(a))-0*a,-6+R*(1-np.sin(a))+2],.68,.09,.6)
brk=np.clip(.30+nz(22,3,3)*.75,0,1);rut=cv2.GaussianBlur(rut,(0,0),1.1)*brk;rim=cv2.GaussianBlur(rim,(0,0),2.2)*brk;h+=-.030*rut+.012*(rim-rut).clip(0)
# feet and hooves
pr=np.zeros((H,W),np.float32)
for k in range(26000):
    a,b=rg.uniform(-32,68),rg.uniform(-17.5,57);u,v=px(a,b)
    if rg.random()>.25+.75*traf[min(H-1,int(v)),min(W-1,int(u))]:continue
    an=rg.normal(0 if abs(b+5.7)<9 else 90,40);
    if rg.random()<.8:cv2.ellipse(pr,(int(u),int(v)),(int(.125*PX),int(.045*PX)),an,0,360,float(rg.uniform(.3,1)),-1,cv2.LINE_AA)
    else:[cv2.ellipse(pr,(int(u+q*2.2*np.sin(np.radians(an))),int(v-q*2.2*np.cos(np.radians(an)))),(int(.06*PX),int(.025*PX)),an,0,360,float(rg.uniform(.5,1.4)),-1,cv2.LINE_AA) for q in(-1,1)]
pr=cv2.GaussianBlur(pr,(0,0),.9);h-=.0075*pr-.0035*cv2.GaussianBlur(pr,(0,0),3)
# pebbles, more at the edges
pb=np.zeros_like(h)
for k in range(30000):
    u,v=rg.uniform(0,W),rg.uniform(0,H)
    if rg.random()<traf[int(v),int(u)]*.75:continue
    r=rg.uniform(.6,2.0) if rg.random()<.95 else rg.uniform(2,3.2);cv2.ellipse(pb,((u,v),(r*2.4,r*1.8),rg.uniform(0,180)),float(r*.0030),-1,cv2.LINE_AA)
h+=pb
damp=np.clip(nz(9,5,4)*.32-.22,0,1)+rut*.35;gut=((np.abs(z+15.9)<.17)|(np.abs(z-4.75)<.17)&((x>30)|(x<-9.5))).astype(np.float32)*np.ones_like(x);damp=np.clip(damp+gut*.8,0,1);damp=cv2.GaussianBlur(damp.astype(np.float32),(0,0),2)
g=np.clip(.5+nz(14,6,5)*.10-damp*.22+.05*traf-.10*rut+.03*(pb>0),0,1);st=np.zeros((H,W),np.float32) # straw litter
for k in range(15000):
    a,b=rg.uniform(-32,68),rg.uniform(-17.5,57);u,v=px(a,b);near=min(abs(b+15.5),abs(b-5))<2.5
    if rg.random()>(.8 if near else .12):continue
    an=rg.random()*3.14;l=rg.uniform(3,11);cv2.line(st,(int(u),int(v)),(int(u+l*np.cos(an)),int(v+l*np.sin(an))),float(rg.uniform(.4,1)),1,cv2.LINE_AA)
h+=st*.002;stony=np.clip(.30+nz(16,7,4)*.30+.35*(1-traf)-.15*rut,0,1)
k=PX/2;dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k*2.6;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k*2.6;l=np.sqrt(1+dx*dx+dy*dy);ao=np.clip(1+(h-cv2.GaussianBlur(h,(0,0),6))*26,.35,1)
out=ROOT+'/jongno/tex/';cv2.imwrite(out+'h_gn.jpg',(np.stack([ao,-dy/l*.5+.5,-dx/l*.5+.5],-1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,84]);m=np.stack([st*.9,np.clip(damp,0,1),g],-1) if 0 else np.stack([damp*.8,g*(1-st*.0)+st*.3,stony],-1);cv2.imwrite(out+'h_gm.jpg',(np.clip(cv2.resize(m,(2048,1536),interpolation=cv2.INTER_AREA),0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86])
np.save(ROOT+'/blend/gnd_h.npy',cv2.resize(h.astype(np.float32),(800,600),interpolation=cv2.INTER_AREA));import os;print([os.path.getsize(out+f)//1000 for f in('h_gn.jpg','h_gm.jpg')])
