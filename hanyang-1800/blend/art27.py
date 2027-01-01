import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Name boards of Changuigung; twenty-seventh part of tex/h_art.jpg -> blend/art2.json, in the last free places of the sheet (after this it has to grow again)
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3456,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));assert 's:彰義宮' not in J,'already drawn';busy=np.ones((3456,2048),bool);busy[3203:]=False
for a,b,c,d in J.values():busy[max(0,int(b*1036-2)):int(d*1036+3),max(0,int(a*2048-2)):int(c*2048+3)]=True
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-1):y+h+1,max(0,x-1):x+w+1]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
half=lambda t,w,h,*c:names(t,w*2,h*2,*c).resize((w,h),Image.LANCZOS) # drawn at twice the size, so that the border stays thin
W=((226,218,200),(24,22,24),(96,70,46))
put('s:彰義宮',half('彰義宮',88,30))
for t in('懿昭廟','藏譜閣'):put('s:'+t,half(t,84,28))
for t in('養性軒','咸一齋'):put('s:'+t,half(t,76,26,*W))
for t in('臺淸軒','永慕堂','日閑齋','二酉軒','四美堂','六德齋','玖思齋','八祥檻','三吾軒','七相樓'):put('s:'+t,half(t,72,24,*W))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/m.png',out[3200:])
