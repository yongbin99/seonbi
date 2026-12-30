import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# painted ornament (dancheong) and printed cloth -> jongno/tex/h_art.jpg + blend/art.json (rects as uv x0,y0,x1,y1; v grows downward)
import numpy as np,cv2,json
S=2048;I=np.zeros((S,S,3),np.float32);K={}
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
G,GD,R,O,Y,W,B,BL,K_=map(hx,('#2f6e5a','#1f5145','#9c3524','#c8663a','#d8b25a','#ece4d0','#3c5f8c','#8fb0c0','#1c1a18'))
def rect(n,x,y,w,h):K[n]=[(x+1.5)/S,(y+1.5)/S,(x+w-1.5)/S,(y+h-1.5)/S];return I[y:y+h,x:x+w]
def aa(m):return cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
def lay(a,m,c):a[:]=a*(1-aa(m))+c*aa(m)
def lotus(a,cx,cy,r,n=8,cols=(W,O,R,Y,G)):
    h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(x-cx,y-cy)/r;t=np.arctan2(y-cy,x-cx)
    pet=lambda ph,k:.62+k*np.abs(np.cos((t+ph)*n/2))
    lay(a,d<1.0,cols[4]);lay(a,d<pet(0,.36),cols[0]);lay(a,d<pet(0,.36)-.05,cols[1]);lay(a,d<(pet(0,.36)-.16),cols[2]);lay(a,d<.50,cols[0]);lay(a,d<.46,cols[3]);lay(a,d<.26,cols[2]);lay(a,d<.20,cols[0]);lay(a,d<.15,cols[4])
# beam strip 2048 x 200: ornament at both ends, plain green field with a red-white border
a=rect('beam',0,0,2048,200);a[:]=G;y,x=np.mgrid[0:200,0:2048].astype(np.float32);X=np.minimum(x,2047-x);yc=np.abs(y-99.5)
xs=0
for c,wd in((R,34),(W,5),(B,22),(BL,10),(W,5),(GD,26),(W,5)):lay(a,(X>=xs)&(X<xs+wd),c);xs+=wd
wave=lambda o:o+46*np.cos(y/200*2*np.pi*1.0+np.pi)*1.0
for off,c in((330,W),(324,R),(300,O),(282,Y),(268,W),(262,B),(238,BL),(222,W),(216,GD)):lay(a,(X>=xs)&(X<wave(off)+0*x),c)
for sx in(188,2047-188):lotus(a,sx,100,82)
lay(a,(yc>93),K_);lay(a,(yc>84)&(yc<=93),W*.9);
# short beam (one narrow bay)
a=rect('beam2',0,204,1024,200);y,x=np.mgrid[0:200,0:1024].astype(np.float32);X=np.minimum(x,1023-x);yc=np.abs(y-99.5);a[:]=G;xs=0
for c,wd in((R,34),(W,5),(B,22),(W,5),(GD,26),(W,5)):lay(a,(X>=xs)&(X<xs+wd),c);xs+=wd
for off,c in((318,W),(312,R),(290,O),(274,Y),(262,W),(256,B),(234,W),(228,GD)):lay(a,(X>=xs)&(X<off+40*np.cos(y/200*2*np.pi+np.pi)),c)
for sx in(182,1023-182):lotus(a,sx,100,78)
lay(a,yc>93,K_);lay(a,(yc>84)&(yc<=93),W*.9)
# purlin strip: diagonal silk-band pattern in the middle
a=rect('purlin',1028,204,1020,200);y,x=np.mgrid[0:200,0:1020].astype(np.float32);X=np.minimum(x,1019-x);a[:]=G
for i,(c,wd) in enumerate(((R,40),(W,6),(O,26),(Y,14),(W,6),(B,30),(BL,14),(W,6),(GD,40),(W,6))):
    x0=sum(w for _,w in((R,40),(W,6),(O,26),(Y,14),(W,6),(B,30),(BL,14),(W,6),(GD,40),(W,6))[:i]);lay(a,(X>=x0)&(X<x0+wd),c)
# rafter ends
a=rect('raft',0,408,256,256);a[:]=GD;lotus(a,128,128,126,8,(W,Y,R,Y,B))
a=rect('buyeon',260,408,256,256);a[:]=GD;y,x=np.mgrid[0:256,0:256].astype(np.float32);d=np.maximum(np.abs(x-127.5),np.abs(y-127.5));lay(a,d<112,W);lay(a,d<104,R);lay(a,d<80,Y);lay(a,(np.abs(x-127.5)+np.abs(y-127.5))<84,G);lay(a,np.hypot(x-127.5,y-127.5)<34,W);lay(a,np.hypot(x-127.5,y-127.5)<26,R)
# contour-striped brackets, painted by distance from the outline
def stripe(n,x,y,w,h,pts,base=G):
    a=rect(n,x,y,w,h);m=np.zeros((h,w),np.uint8);q=np.asarray(pts,float);lo,hi=q.min(0),q.max(0);p=np.c_[(q[:,0]-lo[0])/(hi[0]-lo[0])*(w-1),(1-(q[:,1]-lo[1])/(hi[1]-lo[1]))*(h-1)];cv2.fillPoly(m,[p.round().astype(np.int32)],1);m=cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT);d=cv2.distanceTransform(m,cv2.DIST_L2,5)[1:-1,1:-1];a[:]=R
    for t,c in((0,K_),(3,W),(9,R),(20,O),(30,Y),(37,W),(42,base),(62,GD),(66,base)):lay(a,d>t,c)
from brackets import WING,WING2,HWA
stripe('wing',0,670,640,360,WING);stripe('wing2',650,670,640,300,WING2,B*.9+G*.1);stripe('hwaban',1300,670,360,300,HWA,B)
# column-head band (jusim): wraps round
a=rect('head',520,408,512,256);y,x=np.mgrid[0:256,0:512].astype(np.float32);a[:]=R*.92
for y0,c in((0,G),(60,W),(66,B),(96,BL),(108,W),(114,O),(134,Y),(146,W),(152,R*.92)):lay(a,y>=y0,c)
zz=152+26*np.abs(((x/64)%1)*2-1)*1.0;lay(a,(y>146)&(y<zz),GD);lay(a,(y>=zz)&(y<zz+5),W)
# damask cloth patterns (light, tinted by the vertex colour)
def cloth(n,x,y,f):
    a=rect(n,x,y,256,256);yy,xx=np.mgrid[0:256,0:256].astype(np.float32);v=f(xx/256,yy/256);th=.5+.5*np.sin(xx*np.pi/1.5);a[:]=(.80+.16*cv2.GaussianBlur(v.astype(np.float32),(0,0),1)+.03*th)[...,None]
def cloud(x,y):
    o=np.zeros_like(x)
    for cx,cy in((.25,.25),(.75,.75)):
        for dx,dy,r in((0,0,.10),(.09,.02,.07),(-.09,.02,.07),(.04,-.07,.06),(-.04,-.07,.06)):
            d=np.hypot(x-cx-dx,y-cy-dy);o=np.maximum(o,(d<r)&(d>r*.55)|(d<r*.3))
    return o
cloth('silk1',1036,408,cloud);cloth('silk2',1296,408,lambda x,y:((np.abs((x*4)%1-.5)+np.abs((y*4)%1-.5))<.28)|(np.abs(np.abs((x*4)%1-.5)+np.abs((y*4)%1-.5)-.42)<.05));cloth('silk3',1556,408,lambda x,y:np.hypot((x*3)%1-.5,(y*3)%1-.5)<.30*(.7+.3*np.cos(5*np.arctan2((y*3)%1-.5,(x*3)%1-.5))))
cv2.imwrite(ROOT+'/jongno/tex/h_art.jpg',(np.clip(I,0,1)*255+.5).astype(np.uint8)[:1036,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
for k in K:K[k][1]*=S/1036;K[k][3]*=S/1036
json.dump(K,open(ROOT+'/blend/art.json','w'));print({k:[round(q,3) for q in v] for k,v in K.items()})
