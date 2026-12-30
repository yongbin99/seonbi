import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Heunginjimun: the four characters of its board, one tile each, and two shop boards for the Ihyeon market; eighth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';Y0,H2=2882,3010;K.clear();out=cv2.imread(P);assert out.shape==(H2,2048,3) # free space beside the tavern lantern
def tile(c):im,d=big(124,124,(22,20,20));glyph(im,c,62*X4,62*X4,104*X4,(236,230,214));return small(im)
x=640
for k,im in[('h:'+c,tile(c)) for c in'興仁之門']+[('s:'+t,names(t,230,88,(52,38,26),(230,220,196),(74,54,36))) for t in('米廛','鐵物')]:
    im=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=im.shape[:2];out[Y0:Y0+h,x:x+w]=im;K[k]=[(x+1.5)/2048,(Y0+1.5)/1036,(x+w-1.5)/2048,(Y0+h-1.5)/1036];x+=w+16
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/pa.png',out[2880:,600:1700]);print(K)
