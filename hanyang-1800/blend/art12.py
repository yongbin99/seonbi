import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Bukchon: the two boards of Park Ji-won's house and a rubbing of the star chart of 1395 (its rings, the band of the Milky Way and 28 lodges; the single stars are only suggested); twelfth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3)
def place(k,im,x,y,s=1):
    a=np.asarray((small(im) if s else im).convert('RGB'))[:,:,::-1];h,w=a.shape[:2];o=out[y:y+h,x:x+w];assert o.shape[:2]==(h,w) and o.std((0,1)).max()<12,(k,o.shape,o.std((0,1)));out[y:y+h,x:x+w]=a;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
def sky(w=170,h=196):
    s=8;W,H=w*s,h*s;im=np.full((H,W,3),(30,32,38),'u1');g=np.random.default_rng(1395);im=np.clip(im+g.normal(0,5,(H,W,1)),0,255).astype('u1').copy();c=(W//2,int(H*.60));R=int(W*.44);I=(226,220,204);D=(150,146,136)
    mw=np.zeros((H,W),'f4');t=np.linspace(0,2*np.pi,200);P_=np.c_[c[0]+R*.30+np.cos(t)*R*.72,c[1]-R*.12+np.sin(t)*R*.78].astype(int);cv2.polylines(mw,[P_],True,1,int(R*.13));k=np.zeros((H,W),'u1');cv2.circle(k,c,R,1,-1);mw=cv2.GaussianBlur(mw*k,(0,0),6)[...,None];im=np.clip(im*(1-mw*.4)+np.array((120,122,126))*mw*.4,0,255).astype('u1').copy()
    for r,th in((1.,5),(1.07,3),(.23,3),(.62,3)):cv2.circle(im,c,int(R*r),I,th,cv2.LINE_AA)
    cv2.circle(im,(c[0]+int(R*.22),c[1]-int(R*.10)),int(R*.62),D,3,cv2.LINE_AA)
    for a in np.cumsum(np.r_[0,g.dirichlet(np.ones(28)*6)])*2*np.pi:
        d=np.array([np.cos(a),np.sin(a)]);cv2.line(im,tuple(int(v) for v in np.array(c)+d*R*.23),tuple(int(v) for v in np.array(c)+d*R),D,1,cv2.LINE_AA)
    for _ in range(210): # small figures of joined stars
        a=g.uniform(0,6.283);q=np.array(c)+np.array([np.cos(a),np.sin(a)])*R*np.sqrt(g.uniform(.0,.93));p=None
        for j in range(int(g.integers(1,7))):
            if np.hypot(*(q-c))>R*.97:break
            if p is not None:cv2.line(im,tuple(int(v) for v in p),tuple(int(v) for v in q),D,2,cv2.LINE_AA)
            cv2.circle(im,tuple(int(v) for v in q),int(g.integers(4,8)),I,-1,cv2.LINE_AA);p=q;q=q+g.normal(0,R*.045,2)
    im=Image.fromarray(im);d=ImageDraw.Draw(im)
    for i,t in enumerate('天象列次分野之圖'):glyph(im,t,W*(.93-i*.123),H*.055,W*.085,(230,224,208))
    for y0,y1 in((.11,.185),(.945,.985)):
        for x in np.arange(.05,.96,.028):d.line([(x*W,y0*H),(x*W,(y1-g.uniform(0,.02))*H)],fill=(140,136,128),width=5)
    return im.resize((w,h),Image.LANCZOS)
place('t:sky',sky(),1868,410,0);place('s:桂山艸堂',names('桂山艸堂',132,40),1868,612,0);place('s:叢桂書塾',names('叢桂書塾',132,40),1868,654,0)
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
cv2.imwrite(WORK+'/m.png',cv2.resize(out[400:705,1850:2048],None,fx=3,fy=3));print(list(K))
