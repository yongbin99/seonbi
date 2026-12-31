import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Jungchon: board of the hall of questioning in the State Tribunal (the boards of the offices are on the first sheet), two papers from the doors of pharmacies, a landscape in outline as the court painters prepared it; fifteenth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));USED={**{k:v for k,v in json.load(open(ROOT+'/blend/art.json')).items() if isinstance(v,list) and len(v)==4},**J}
busy=np.zeros((3010,2048),bool)
for n,(a0,b0,a1,b1) in USED.items():
    x0,x1=sorted((a0*2048,a1*2048));y0,y1=sorted((b0*1036,b1*1036));busy[max(0,int(y0)-2):int(y1)+3,max(0,int(x0)-2):int(x1)+3]=True
g_=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype('f4');sd=np.sqrt(np.maximum(cv2.blur(g_*g_,(9,9))-cv2.blur(g_,(9,9))**2,0));busy|=sd>9
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
def paper(t,w=44,h=122):
    im,d=big(w,h,(232,220,190));s=X4;st=(h-8)/len(t)
    for i,c in enumerate(t):glyph(im,c,w/2*s,(4+st*(i+.5))*s,28*s,(34,28,24))
    return small(im)
def outline(w=112,h=62): # hills, a pine, a pavilion by the water: ink lines only, a first wash on the far hills
    s=8;W,H=w*s,h*s;im=np.full((H,W,3),(214,228,236),'u1');g=np.random.default_rng(1800);x=np.arange(W)
    def hill(c,a,b,col,fillc=None,th=4):
        y=c-a*np.exp(-((x-b[0]*W)/(b[1]*W))**2)*H-a*.45*np.exp(-((x-(b[0]+.13)*W)/(b[1]*.5*W))**2)*H+cv2.GaussianBlur(g.normal(0,1,(1,W)).astype('f4'),(0,0),14)[0]*26;p=np.c_[x,y].astype(int)
        if fillc:q=im.copy();cv2.fillPoly(q,[np.vstack([p,[[W,int(c)],[0,int(c)]]])],fillc);im[:]=cv2.addWeighted(q,.55,im,.45,0)
        cv2.polylines(im,[p[(y<c-6)]],False,col,th,cv2.LINE_AA)
    hill(H*.72,.42,(.24,.12),(70,66,62),(196,190,170));hill(H*.74,.30,(.52,.10),(80,76,70),(204,200,184));hill(H*.88,.30,(.86,.10),(40,38,36),None,6)
    for y in(.80,.86,.92):cv2.line(im,(int(W*.1),int(H*y)),(int(W*.6),int(H*y+4)),(150,146,140),2,cv2.LINE_AA)
    cv2.polylines(im,[np.array([[.80,.86],[.79,.66],[.82,.48],[.78,.30]])@np.diag([W,H]).astype(int)] if 0 else [(np.array([[.80,.86],[.79,.66],[.82,.48],[.78,.30]])*[W,H]).astype(int)],False,(34,32,30),9,cv2.LINE_AA)
    for a,b in((.78,.28),(.72,.36),(.85,.42),(.74,.50)):cv2.ellipse(im,(int(a*W),int(b*H)),(int(.07*W),int(.05*H)),0,180,360,(34,32,30),5,cv2.LINE_AA)
    P_=(np.array([[.42,.84],[.42,.72],[.38,.70],[.45,.62],[.52,.70],[.48,.72],[.48,.84]])*[W,H]).astype(int);cv2.polylines(im,[P_],False,(30,28,26),5,cv2.LINE_AA)
    return Image.fromarray(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1])
put('t:line',outline())
for t in('神農遺業','萬病回春'):put('i:'+t,paper(t))
for t in('虎頭閣',):put('s:'+t,names(t,118,42))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
n=len(K);t=[]
for k,(a,b,c,d) in K.items():q=out[int(b*1036):int(d*1036),int(a*2048):int(c*2048)];t.append(cv2.copyMakeBorder(q,0,130-q.shape[0],0,130-q.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite(WORK+'/m.png',cv2.resize(np.hstack(t),None,fx=1.6,fy=1.6))
