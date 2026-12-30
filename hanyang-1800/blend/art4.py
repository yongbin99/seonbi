import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Changgyeonggung: name boards; fourth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';Y0,H2=2590,2842;K.clear();out=np.zeros((H2-Y0,2048,3),np.uint8)
for i,t in enumerate('弘化門 明政門 明政殿 賓陽門 文政殿 文政門 崇文堂 涵仁亭 歡慶殿 景春殿 養和堂 迎春軒 集福軒 慈慶殿 環翠亭 壽康齋 宣仁門 月覲門'.split()):
    x,y=(i%8)*254,(i//8)*84;im=np.asarray(names(t).convert('RGB'))[:,:,::-1];h,w=im.shape[:2];out[y:y+h,x:x+w]=im;K['s:'+t]=[(x+1.5)/2048,(Y0+y+1.5)/1036,(x+w-1.5)/2048,(Y0+y+h-1.5)/1036]
old=cv2.imread(P)[:Y0];assert old.shape==(Y0,2048,3);cv2.imwrite(P,np.vstack([old,out]),[cv2.IMWRITE_JPEG_QUALITY,93]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/m.png',out);print(len(J),1036/H2)
