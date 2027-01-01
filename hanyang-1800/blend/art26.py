import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Name boards of the nunneries at Dumopo and below Cheonjangsan; twenty-sixth part of tex/h_art.jpg -> blend/art2.json, in the free places of the sheet
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3456,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));assert 's:極樂殿' not in J,'already drawn';busy=np.ones((3456,2048),bool);busy[3203:]=False
for a,b,c,d in J.values():busy[max(0,int(b*1036-4)):int(d*1036+5),max(0,int(a*2048-4)):int(c*2048+5)]=True
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
for t,w,h in(('極樂殿',130,46),('彌陀寺',88,30),('淸凉寺',88,30)):put('s:'+t,names(t,w,h))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/m.png',out[3200:])
