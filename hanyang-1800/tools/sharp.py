import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))
# sharp surfaces for the local edition: the 16 layers of jongno/tex/h_alb.jpg and h_nrm.jpg at twice the size -> jongno/tex/sharp/{a,n}{0..3}.jpg (2x2 layers of 2048 each).
# Every layer keeps the look of the smaller sheet; only the finest detail is new, taken from the 2k version of the same scan, or drawn where there is no scan.
import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
R=ROOT+'/raw/ph/';O=ROOT+'/jongno/tex/sharp/';S=2048;_o.makedirs(O,exist_ok=True)
rd=lambda p:cv2.imread(p)[:,:,::-1].astype(np.float32)/255
sq=lambda a:cv2.resize(a,(S,S),interpolation=cv2.INTER_AREA) if a.shape[:2]!=(S,S) else a # one scan is four pixels too tall
A,N=rd(ROOT+'/jongno/tex/h_alb.jpg'),rd(ROOT+'/jongno/tex/h_nrm.jpg')
def up(a): # twice the size, wrapping round
    p=cv2.copyMakeBorder(a,8,8,8,8,cv2.BORDER_WRAP);return cv2.resize(p,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)[16:-16,16:-16]
half=lambda a:cv2.resize(a,(S//2,S//2),interpolation=cv2.INTER_AREA)
fine=lambda a:a-up(half(a)) # what the smaller sheet cannot hold
def scan(n,rot):
    a,b=sq(rd(R+n+'_diff_2k.jpg')),sq(rd(R+n+'_nor_gl_2k.jpg'))[...,:2]*2-1
    if rot:a=np.rot90(a).copy();b=np.rot90(b).copy();x,y=b[...,0].copy(),b[...,1].copy();b[...,0]=-y;b[...,1]=x
    l=a@np.array([.3,.6,.1],np.float32);return l/l.mean(),b
def grain(seed,sx,sy): # fine noise, stretched along one direction
    g=np.random.default_rng(seed).standard_normal((S,S)).astype(np.float32);p=cv2.copyMakeBorder(g,32,32,32,32,cv2.BORDER_WRAP);p=cv2.GaussianBlur(p,(0,0),sigmaX=sx,sigmaY=sy)[32:-32,32:-32];return p/p.std()
def slope(h,k):return np.stack([-(np.roll(h,-1,1)-np.roll(h,1,1))*k,(np.roll(h,-1,0)-np.roll(h,1,0))*k],-1)
# layer: scan, turned, contrast, relief
L={0:('concrete_wall_007',0,1.25,1.2),1:('rough_wood',0,1.15,1.1),2:('old_wood_floor',1,1.1,1.1),3:('wood_table_worn',1,.55,1.),4:('rough_wood',0,.25,.75),5:('rock_boulder_dry',0,.6,.7),6:('white_plaster_02',0,.8,1.3),7:('clay_plaster',0,1.2,1.4),9:('brown_mud_dry',0,.95,1.),10:('gravelly_sand',0,1.1,1.5),12:('rough_linen',0,1.6,1.2),13:('metal_plate_02',0,1.3,.3),14:('rock_boulder_dry',0,1.1,1.2)}
G={5:(.9,.9,.035,.05),8:(5.,.7,.012,.03),11:(3.,.6,.05,.10),15:(9.,.6,.006,.01)} # drawn: blur across and down, strength in colour, in relief
def layer(i):
    y,x=i//4*1024,i%4*1024;a,n=up(A[y:y+1024,x:x+1024]),up(N[y:y+1024,x:x+1024])
    if i in L:
        s,rot,c,k=L[i];l,b=scan(s,rot);a=a*np.clip(1+fine(l)*c,.4,1.8)[...,None];n[...,:2]+=fine(b)*k*.5
    if i in G:
        sx,sy,c,k=G[i];g=grain(100+i,sx,sy)
        if i==8:g=(g+grain(208,.7,5.))/1.41
        a=a*np.clip(1+g*c,.6,1.4)[...,None];n[...,:2]+=slope(g,k)*.5
    return np.clip(a,0,1),np.clip(n,0,1)
def sheet(q):
    a=np.zeros((S*2,S*2,3),np.float32);n=a.copy()
    for j in range(4):y,x=j//2*S,j%2*S;a[y:y+S,x:x+S],n[y:y+S,x:x+S]=layer(q*4+j)
    for t,v in(('a',a),('n',n)):cv2.imwrite(O+f'{t}{q}.jpg',(v*255+.5).astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,88])
    return [_o.path.getsize(O+f'{t}{q}.jpg')//1000 for t in 'an']
if __name__=='__main__':
    with ThreadPoolExecutor(2) as p:print('kB',list(p.map(sheet,range(4))))
