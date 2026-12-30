import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Boards of Gyeonghuigung: names of the halls that are not in the city's own drawing; eleventh part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3)
def place(k,im,x,y,s=1):
    a=np.asarray((small(im) if s else im).convert('RGB'))[:,:,::-1];h,w=a.shape[:2];o=out[y:y+h,x:x+w];assert o.shape[:2]==(h,w) and o.std((0,1)).max()<12,(k,o.shape,o.std((0,1)));out[y:y+h,x:x+w]=a;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
AT=[(868,1340),(868,1384),(608,1604),(724,1604),(1920,2316),(1920,2360),(1920,2404),(1920,2448),(1920,2492),(1920,2536),(1028,2016),(1144,2016)]
for t,(x,y) in zip(('建明門','尊賢閣','德游堂','龍飛樓','鳳翔樓','魚藻堂','光明殿','靈鷲亭','春和亭','泰寧門','四勿軒','崇陽門'),AT):place('s:'+t,names(t,110,40),x+2,y+2,0)
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
cv2.imwrite(WORK+'/m.png',np.concatenate([np.concatenate([out[y:y+44,x:x+114] for x,y in AT[i:i+4]],1) for i in(0,4,8)]));print(list(K))
