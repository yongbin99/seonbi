import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# City wall: the board of Hongjimun, the list of the victors of 1623 at Changuimun (only names that are certain) and two builders' marks cut into the wall; fourteenth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));USED={**{k:v for k,v in json.load(open(ROOT+'/blend/art.json')).items() if isinstance(v,list) and len(v)==4},**J}
def place(k,im,x,y):
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];o=out[y:y+h,x:x+w];assert o.shape[:2]==(h,w) and o.std((0,1)).max()<12,(k,o.shape,o.std((0,1)))
    for n,(a0,b0,a1,b1) in USED.items():
        x0,x1=sorted((a0*2048,a1*2048));y0,y1=sorted((b0*1036,b1*1036));assert n==k or x1<x or x0>x+w or y1<y or y0>y+h,(k,'covers',n)
    out[y:y+h,x:x+w]=a;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
def roll(w=257,h=92): # heading and seven names of the first and second rank, columns from the right
    im,d=big(w,h,(24,22,20));s=X4
    for r in((0,0,w,6),(0,h-6,w,h),(0,0,6,h),(w-6,0,w,h)):d.rectangle([q*s for q in r],fill=(120,40,32))
    for i,c in enumerate('靖社功臣'):glyph(im,c,(w-24)*s,(16.5+i*19.7)*s,19*s,(236,230,214))
    for j,t in enumerate(('金瑬','李貴','申景禛','李曙','崔鳴吉','具宏','沈命世')):
        for i,c in enumerate(t):glyph(im,c,(w-54-j*27.6)*s,(20+i*(52/(len(t)-1)))*s,16.5*s,(226,220,204))
    return small(im)
def cut_(t,w,h): # letters cut into granite
    s=X4;g=np.random.default_rng(len(t)*7+w);n=cv2.resize(g.normal(0,1,(h//3,w//3)).astype('f4'),(w*s,h*s),interpolation=cv2.INTER_CUBIC);f=g.normal(0,1,(h*s//3,w*s//3)).astype('f4');f=cv2.resize(f,(w*s,h*s));a=np.array((172,163,148),'f4')[None,None]+n[...,None]*7+f[...,None]*9;im=Image.fromarray(np.clip(a,0,255).astype('u1'));st=h/len(t)
    for i,c in enumerate(t):glyph(im,c,(w/2+.8)*s,(st*(i+.5)+.8)*s,min(w,st)*.86*s,(206,198,184));glyph(im,c,w/2*s,st*(i+.5)*s,min(w,st)*.86*s,(70,63,54))
    return small(im)
place('t:gong',roll(),1668,882);place('s:弘智門',names('弘智門',116,44),1930,882);place('i:sang',cut_('生字六百尺',35,114),1862,1939);place('i:gyeong',cut_('慶山始面',35,102),1902,1939)
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
cv2.imwrite(WORK+'/m.png',np.vstack([cv2.resize(out[878:978,1660:2048],None,fx=2,fy=2),cv2.resize(out[1936:2056,1854:2048],None,fx=4,fy=4)]));print(list(K))
