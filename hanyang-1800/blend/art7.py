import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Chilpae: board of the seventh patrol, the character on the tavern's lantern; seventh part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';Y0,H2=2926,3010;K.clear();out=cv2.imread(P);assert out.shape==(H2,2048,3) # free space beside the last board
x=300
for t,w,bg,fg,rim in(('七牌',200,(58,42,28),(232,222,200),(74,54,36)),('酒',84,(240,226,190),(28,22,18),(240,226,190))):
    im=np.asarray(names(t,w,80 if w>90 else 84,bg,fg,rim).convert('RGB'))[:,:,::-1];h,w=im.shape[:2];h=min(h,H2-Y0);out[Y0:Y0+h,x:x+w]=im[:h];K['s:'+t]=[(x+1.5)/2048,(Y0+1.5)/1036,(x+w-1.5)/2048,(Y0+h-1.5)/1036];x+=w+24
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));print(K)
