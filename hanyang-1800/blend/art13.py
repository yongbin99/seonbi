import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Sajik: name boards of the altar office; thirteenth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3)
def place(k,im,x,y):
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];o=out[y:y+h,x:x+w];assert o.shape[:2]==(h,w) and o.std((0,1)).max()<12,(k,o.shape,o.std((0,1)));out[y:y+h,x:x+w]=a;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
for i,(t,w) in enumerate((('社稷署',132),('安香廳',132),('典祀廳',132),('祭器庫',132),('樂器庫',132),('遮帳庫',132),('部將直所',160),('樂工廳',132))):place('s:'+t,names(t,w,44),650+i*168,984)
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
cv2.imwrite(WORK+'/m.png',out[970:1036,640:2048]);print(list(K))
