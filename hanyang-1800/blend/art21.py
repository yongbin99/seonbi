import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# The northern sites: name boards of the Altar of Great Gratitude and its gates, of the shrines of two royal consorts and of the king's children, and of the offices near them; twenty-first part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3200,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));USED={**{k:v for k,v in json.load(open(ROOT+'/blend/art.json')).items() if isinstance(v,list) and len(v)==4},**J}
busy=np.zeros((3200,2048),bool)
for n,(a0,b0,a1,b1) in USED.items():
    x0,x1=sorted((a0*2048,a1*2048));y0,y1=sorted((b0*1036,b1*1036));busy[max(0,int(y0)-2):int(y1)+3,max(0,int(x0)-2):int(x1)+3]=True
g_=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype('f4');sd=np.sqrt(np.maximum(cv2.blur(g_*g_,(3,3))-cv2.blur(g_,(3,3))**2,0));busy|=sd>14
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
assert 's:冽泉門' not in USED,'already drawn'
for t,w,h in(('冽泉門',112,40),('朝宗門',112,38),('拱北門',112,38),('敬奉閣',112,38),('毓祥宮',112,40),('冷泉亭',112,38),('宣禧宮',112,40),('捲草閣',112,38),('內資寺',112,38),('內需司',112,38),('壽進宮',112,38),('漢旅廳',112,38)):put('s:'+t,names(t,w,h))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
t=[cv2.copyMakeBorder(out[int(b*1036):int(d*1036),int(a*2048):int(c*2048)],0,3,0,3,cv2.BORDER_CONSTANT)[:38,:112] for a,b,c,d in K.values()]
cv2.imwrite(WORK+'/m.png',cv2.resize(np.vstack([np.hstack(t[:4]),np.hstack(t[4:8]),np.hstack(t[8:12])]),None,fx=2,fy=2))
