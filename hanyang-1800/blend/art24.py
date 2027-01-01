import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# The valley outside Changuimun: name boards of the pavilion, the camp, the paper works, the granary and the shooting pavilion; twenty-fourth part of tex/h_art.jpg -> blend/art2.json, in the free places of the sheet
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3456,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));assert 's:洗劍亭' not in J,'already drawn';busy=np.ones((3456,2048),bool);busy[3203:]=False
for a,b,c,d in J.values():busy[max(0,int(b*1036-4)):int(d*1036+5),max(0,int(a*2048-4)):int(c*2048+5)]=True
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
def vert(t,w,h,bg,fg,rim=None,b=3,z=.86): # characters from top to bottom, on a board or on cloth
    im,d=big(w,h,bg);s=X4
    if rim:[d.rectangle([q*s for q in r],fill=rim) for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h))]
    m=h*.03+b;e=(h-2*m)/len(t);[glyph(im,c,w/2*s,(m+e*(i+.5))*s,int(min((w-2*b)*z,e*z)*s),fg) for i,c in enumerate(t)];return small(im)
GO=(214,170,78);BLK=(24,22,24)
for t,w,h in(('洗劍亭',116,42),('摠戎廳',116,42),('造紙署',104,40)):put('s:'+t,names(t,w,h))
for t,w,h in(('平倉',72,38),('射亭',72,38)):put('s:'+t,names(t,w,h,(150,120,82),(34,26,20),(96,70,46)))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/m.png',out[3200:])
