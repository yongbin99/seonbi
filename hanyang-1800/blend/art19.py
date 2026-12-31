import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Namchon: name boards of the royal portrait hall, the shrine of Lady Kim, the Royal Guards' South Branch with its pavilion and stores, the South School and the mountain shrine; the painted spirits of that shrine; nineteenth part of tex/h_art.jpg -> blend/art2.json. The sheet was full: it grows here from 3010 to 3200 rows, so the page and Unreal read it at 1036/3200
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3);out=np.vstack([out,np.zeros((190,2048,3),out.dtype)]);J=json.load(open(ROOT+'/blend/art2.json'));USED={**{k:v for k,v in json.load(open(ROOT+'/blend/art.json')).items() if isinstance(v,list) and len(v)==4},**J}
busy=np.zeros((3200,2048),bool);busy[:3012]=True
for n,(a0,b0,a1,b1) in USED.items():
    x0,x1=sorted((a0*2048,a1*2048));y0,y1=sorted((b0*1036,b1*1036));busy[max(0,int(y0)-2):int(y1)+3,max(0,int(x0)-2):int(x1)+3]=True
g_=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype('f4');sd=np.sqrt(np.maximum(cv2.blur(g_*g_,(3,3))-cv2.blur(g_,(3,3))**2,0));busy|=sd>14
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
for t,w,h in(('永禧殿',112,40),('儲慶宮',112,38),('南別營',112,38),('泉雨閣',112,38),('南學',88,38),('南倉',88,38),('下南倉',100,38),('木覓神祠',132,38)):put('s:'+t,names(t,w,h))
def spirit(k,w=116,h=174): # full-face seated spirit in the manner of the later shamans' paintings: flat colour, dark outline
    im=Image.new('RGB',(w*4,h*4),(122,40,30));d=ImageDraw.Draw(im);S_=lambda *q:[v*4 for v in q];P=lambda L:[(x*4,y*4) for x,y in L];ink=(34,26,24);C=w/2
    d.rectangle(S_(4,4,w-4,h-4),fill=(196,176,128));d.rectangle(S_(8,8,w-8,h-8),fill={'king':(58,92,84),'monk':(150,132,92),'mount':(86,104,72),'maid':(150,82,62)}[k])
    if k in('king','maid'):
        d.rectangle(S_(8,h-34,w-8,h-8),fill=(160,120,60))
        for i in range(8):d.line(S_(8+i*12,h-34,2+i*14,h-8),fill=(120,84,40),width=3)
    else:[d.polygon(P([(a-26,h-8),(a,h-8-q),(a+26,h-8)]),fill=c,outline=ink) for a,q,c in((18,74,(60,92,84)),(86,86,(70,104,88)),(52,40,(92,84,60)))]
    if k=='mount': # the tiger beside him
        d.ellipse(S_(58,h-52,98,h-16),fill=(206,140,58),outline=ink,width=4);d.ellipse(S_(70,h-66,96,h-42),fill=(214,150,66),outline=ink,width=4);[d.line(S_(62+i*7,h-48,66+i*6,h-34),fill=ink,width=7) for i in range(5)];[d.ellipse(S_(76+i*9,h-58,80+i*9,h-54),fill=(240,230,150),outline=ink,width=3) for i in(0,1)];C=42
    d.ellipse(S_(C-24,16,C+24,64),fill=(214,190,120),outline=(150,110,50),width=5) if k!='maid' else None
    robe={'king':(168,40,32),'monk':(108,104,98),'mount':(214,206,186),'maid':(200,176,60)}[k];low_={'king':(168,40,32),'monk':(108,104,98),'mount':(66,96,120),'maid':(172,40,44)}[k]
    d.polygon(P([(C-13,60),(C+13,60),(C+30,76),(C+42,112),(C+44,h-16),(C-44,h-16),(C-42,112),(C-30,76)]),fill=robe,outline=ink,width=6);d.polygon(P([(C-40,h-46),(C+40,h-46),(C+46,h-14),(C-46,h-14)]),fill=low_,outline=ink,width=6)
    for a in(-26,-13,0,13,26):d.line(S_(C+a*.8,h-44,C+a*1.4,h-16),fill=tuple(int(v*.6) for v in low_),width=4)
    d.polygon(P([(C-30,84),(C+30,84),(C+22,106),(C-22,106)]),fill=tuple(min(255,int(v*1.12)) for v in robe),outline=ink,width=5);d.polygon(P([(C-10,60),(C,78),(C+10,60)]),fill=(240,234,218),outline=ink,width=4)
    d.ellipse(S_(C-6,88,C+6,98),fill=(232,196,156),outline=ink,width=4)
    if k=='king':d.rectangle(S_(C-28,100,C+28,105),fill=(60,110,90),outline=ink,width=3);d.ellipse(S_(C-9,66,C+9,84),fill=(214,170,60),outline=ink,width=4)
    if k=='monk':d.polygon(P([(C-24,70),(C+6,108),(C+16,102),(C-14,62)]),fill=(160,52,36),outline=ink,width=4);[d.ellipse(S_(C+12*math.cos(t)-2,98+12*math.sin(t)-2,C+12*math.cos(t)+2,98+12*math.sin(t)+2),fill=(60,36,26)) for t in np.linspace(0,3.14,9)]
    d.ellipse(S_(C-15,24,C+15,62),fill=(238,206,168),outline=ink,width=5);[d.ellipse(S_(C+s*15-3,38,C+s*15+3,50),fill=(230,196,158),outline=ink,width=3) for s in(1,-1)]
    for s_ in(1,-1):d.arc(S_(C+s_*7-5,34,C+s_*7+5,42),200,340,fill=ink,width=6 if k!='maid' else 3);d.ellipse(S_(C+s_*7-3.6,40,C+s_*7+3.6,44),fill=(250,246,236),outline=ink,width=3);d.ellipse(S_(C+s_*7-1.4,40.4,C+s_*7+1.4,43.6),fill=ink)
    d.line(S_(C-1,42,C-2,50,C+2,50),fill=(150,96,70),width=3);d.ellipse(S_(C-4,53,C+4,56.5),fill=(176,52,44))
    if k in('king','mount'):[d.line(S_(C+a,56,C+a*1.5,78 if k=='mount' else 70),fill=(236,232,222) if k=='mount' else ink,width=4) for a in(-5,-3,-1,1,3,5)];[d.line(S_(C+s_*3,52,C+s_*11,56),fill=(236,232,222) if k=='mount' else ink,width=4) for s_ in(1,-1)]
    if k=='king':d.polygon(P([(C-15,34),(C-13,20),(C-7,12),(C+7,12),(C+13,20),(C+15,34)]),fill=(28,26,30),outline=(190,150,60),width=5);[d.ellipse(S_(C+s_*12-5,6,C+s_*12+5,24),fill=(36,34,38),outline=(190,150,60),width=3) for s_ in(1,-1)]
    if k=='monk':d.polygon(P([(C-24,32),(C,8),(C+24,32)]),fill=(196,168,104),outline=ink,width=5)
    if k=='mount':d.polygon(P([(C-14,32),(C-9,16),(C+9,16),(C+14,32)]),fill=(40,38,42),outline=ink,width=4)
    if k=='maid':d.pieslice(S_(C-16,18,C+16,56),180,360,fill=(26,22,24));d.ellipse(S_(C-10,34,C+10,46),fill=None);d.polygon(P([(C-16,20),(C+16,20),(C+11,8),(C-11,8)]),fill=(40,34,44),outline=(200,150,60),width=5);[d.ellipse(S_(C+a-2.5,8,C+a+2.5,13),fill=c) for a,c in((-9,(200,50,50)),(0,(60,130,110)),(9,(220,180,70)))];[d.ellipse(S_(C+s_*9-2.6,47,C+s_*9+2.6,52),fill=(216,96,84)) for s_ in(1,-1)]
    im=im.resize((w,h),Image.LANCZOS);a=np.asarray(im).astype('f4');r=np.random.default_rng(len(k)+w);a=a*(1+cv2.GaussianBlur(r.normal(0,1,a.shape[:2]).astype('f4'),(0,0),3)[...,None]*.5)*.9+6;return Image.fromarray(np.clip(a,0,255).astype('u1'))
for k in('king','monk','mount','maid'):put('sp:'+k,spirit(k))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
n=len(K);t=[]
for k,(a,b,c,d) in K.items():q=out[int(b*1036):int(d*1036),int(a*2048):int(c*2048)];t.append(cv2.copyMakeBorder(q,0,180-q.shape[0],0,140-q.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite(WORK+'/m.png',cv2.resize(np.hstack(t),None,fx=1.6,fy=1.6))
