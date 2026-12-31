import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# The west road: name boards of the governor's office, of the envoys' gate and hall and of the pavilion at the pond, signs of the medicine shop and the rice shop, the governor's banner; twenty-third part of tex/h_art.jpg -> blend/art2.json, in the free places of the sheet
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3456,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));assert 's:迎恩門' not in J,'already drawn';busy=np.ones((3456,2048),bool);busy[3203:]=False
for a,b,c,d in J.values():busy[max(0,int(b*1036-4)):int(d*1036+5),max(0,int(a*2048-4)):int(c*2048+5)]=True
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
def vert(t,w,h,bg,fg,rim=None,b=3,z=.86): # characters from top to bottom, on a board or on cloth
    im,d=big(w,h,bg);s=X4
    if rim:[d.rectangle([q*s for q in r],fill=rim) for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h))]
    m=h*.03+b;e=(h-2*m)/len(t);[glyph(im,c,w/2*s,(m+e*(i+.5))*s,int(min((w-2*b)*z,e*z)*s),fg) for i,c in enumerate(t)];return small(im)
GO=(214,170,78);BLK=(24,22,24)
for t,w,h in(('畿輔布政司',168,42),('宣化堂',104,40),('觀風閣',104,40),('迎恩門',124,46),('慕華館',116,42),('天然亭',104,40)):put('s:'+t,names(t,w,h))
put('s:米廛',names('米廛',72,40,(150,120,82),(34,26,20),(96,70,46)))
for t in('新設藥局','萬病回春'):put('v:'+t,vert(t,27,104,(226,214,186),(34,28,24),(120,84,54),2,.86))
put('v:巡察使',vert('京畿巡察使',30,104,(40,66,110),(236,222,176),(170,44,34),2,.9))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/m.png',out[3200:])
