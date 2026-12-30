import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Street of ministries: name board of Yeongsugak in the Club of Elders; sixth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';Y0,H2=2926,3010;K.clear();out=np.zeros((H2-Y0,2048,3),np.uint8)
for i,t in enumerate('靈壽閣'.split()):
    x=i*254;im=np.asarray(names(t).convert('RGB'))[:,:,::-1];h,w=im.shape[:2];h=min(h,H2-Y0);out[:h,x:x+w]=im[:h];K['s:'+t]=[(x+1.5)/2048,(Y0+1.5)/1036,(x+w-1.5)/2048,(Y0+h-1.5)/1036]
old=cv2.imread(P)[:Y0];assert old.shape==(Y0,2048,3);cv2.imwrite(P,np.vstack([old,out]),[cv2.IMWRITE_JPEG_QUALITY,93]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));print(len(J),1036/H2)
