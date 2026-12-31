import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# The western quarter: name boards of the guesthouse for envoys, the arsenal, the interpreters' office and the other offices there; open pages of the interpreters' schoolbooks in four scripts; twentieth part of tex/h_art.jpg -> blend/art2.json
# Pages: the first line of the Nogeoldae in Chinese with a Korean gloss, in Mongolian and in Manchu, and the start of the Japanese syllables. Needs MONG=<Noto Sans Mongolian as .ttf> (npm @fontsource/noto-sans-mongolian)
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3200,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));USED={**{k:v for k,v in json.load(open(ROOT+'/blend/art.json')).items() if isinstance(v,list) and len(v)==4},**J}
busy=np.zeros((3200,2048),bool)
for n,(a0,b0,a1,b1) in USED.items():
    x0,x1=sorted((a0*2048,a1*2048));y0,y1=sorted((b0*1036,b1*1036));busy[max(0,int(y0)-2):int(y1)+3,max(0,int(x0)-2):int(x1)+3]=True
g_=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype('f4');sd=np.sqrt(np.maximum(cv2.blur(g_*g_,(3,3))-cv2.blur(g_,(3,3))**2,0));busy|=sd>14
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
assert 's:南別宮' not in USED,'already drawn'
for t,w,h in(('南別宮',112,38),('明雪樓',112,40),('西宴廳',112,38),('皆春亭',112,38),('明禮宮',112,38),('卽阼堂',112,40),('軍器寺',112,38),('太平館',112,38),('宣惠廳',112,38),('司譯院',112,38),('訓局新營',132,38),('西學',88,38),('右捕盜廳',132,38),('奉常寺',112,38)):put('s:'+t,names(t,w,h))
M_=_o.environ['MONG'];font('南',20);
for i_,f_ in enumerate(sorted(glob.glob(WORK+'/w9/g/package/files/gowun-batang-*-400-normal.woff2'))): # npm @fontsource/gowun-batang
    t_=TTFont(f_);t_.flavor=None;o_=WORK+'/ttf/gowun%d.ttf'%i_;c_=[q_ for q_ in t_.getBestCmap() if 0xac00<=q_<0xd7a4]
    if c_:t_.save(o_);[FT.setdefault(q_,o_) for q_ in c_]
INK=(34,30,28)
def page(q,w=150,h=90): # an open book: two printed pages with frame, rules and fold
    s=4;im=Image.new('RGB',(w*s,h*s),(226,214,184));d=ImageDraw.Draw(im)
    for x0 in(6,w/2+4):
        d.rectangle([x0*s,8*s,(x0+w/2-10)*s,(h-8)*s],outline=INK,width=5);d.rectangle([(x0+1.6)*s,9.6*s,(x0+w/2-11.6)*s,(h-9.6)*s],outline=INK,width=2);n=5;b=(w/2-14)/n
        for i in range(n):
            x=x0+2+b*i
            if i:d.line([x*s,10*s,x*s,(h-10)*s],fill=(120,108,90),width=2)
            q(im,d,s,x+b/2,b,11,h-11,i,0 if x0<20 else 1)
    a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype('f4');r=np.random.default_rng(w);a*=(1+.035*cv2.GaussianBlur(r.normal(0,1,a.shape[:2]).astype('f4'),(0,0),6)[...,None]*6);u=np.abs(np.arange(w)-w/2);a*=(1-.42*np.exp(-u/3.2))[None,:,None];return Image.fromarray(np.clip(a,0,255).astype('u1'))
def cols(T,gloss=None): # Chinese way: columns from right to left, the reading in small letters beside
    def q(im,d,s,x,b,y0,y1,i,pg):
        t=T[((0 if pg else 5)+(4-i))%len(T)];k=min(b*(.62 if len(t)>5 else .9),(y1-y0)/max(len(t),5)*.92)
        for j,c in enumerate(t):
            if c!=' ':glyph(im,c,(x-(b*.10 if gloss else 0))*s,(y0+k*(j+.6)*1.06)*s,k*s,INK)
        if gloss:
            g=gloss[((0 if pg else 5)+(4-i))%len(gloss)]
            for j,c in enumerate(g):
                if c!=' ':glyph(im,c,(x+b*.33)*s,(y0+k*(j+.6)*1.06)*s,k*.42*s,INK)
    return q
def tall(T): # Mongol and Manchu: columns from left to right, letters joined downward
    def q(im,d,s,x,b,y0,y1,i,pg):
        t=T[((5 if pg else 0)+i)%len(T)];f=ImageFont.truetype(M_,int(b*.80*s));l=f.getlength(t);g=Image.new('L',(int(l)+8,int(b*1.5*s)));ImageDraw.Draw(g).text((4,b*.75*s),t,font=f,fill=255,anchor='lm',stroke_width=1);g=g.rotate(-90,expand=True)
        if g.height>(y1-y0)*s:g=g.resize((g.width,int((y1-y0)*s)),Image.LANCZOS)
        im.paste(Image.new('RGB',g.size,INK),(int(x*s-g.width/2),int(y0*s)),g)
    return q
MA=['ᠠᠮᠪᠠ ᠠᡤᡝ ᠰᡳ ᠠᡳᠪᡳᠴᡳ ᠵᡳᡥᡝ'];MO=['ᠶᠡᠬᠡ ᠠᠪᠠᠭᠠᠢ ᠴᠢ ᠬᠠᠨᠠᠰᠠ ᠢᠷᠡᠪᠡ']
put('bk:zh',page(cols(['大哥你從那裏來','我從高麗王京來','如今那裏去我往','北京去你幾時離','了王京我這月初','一日離了王京旣','是這月初一日離','了王京到今半箇','月怎麽纔到的這','裏我有一箇火伴'],['큰형님네어드러로셔브터온다']+['']*9)));put('bk:mo',page(tall(MO)));put('bk:ma',page(tall(MA)));put('bk:jp',page(cols(['いろはにほ','へとちりぬ','るをわかよ','たれそつね','ならむうゐ','のおくやま','けふこえて','あさきゆめ','みしゑひも','せす'])))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
n=len(K);t=[]
for k,(a,b,c,d) in K.items():q=out[int(b*1036):int(d*1036),int(a*2048):int(c*2048)];t.append(cv2.copyMakeBorder(q,0,130-q.shape[0],0,180-q.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite(WORK+'/m.png',cv2.resize(np.vstack([np.hstack(t[:9]),np.hstack(t[9:18])]),None,fx=1.2,fy=1.2))
