import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Name boards, writing and paintings -> jongno/tex/art.jpg + jongno/data/art.json
import glob,json,sys,math;sys.path.insert(0,'tools')
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ndi
from palaces import B
from places import P as PL
F=WORK+'/npm/node_modules/@fontsource/'
import os
def load(pk,wt='400'):
    m={}
    for f in glob.glob(f'{F}{pk}/files/*-{wt}-normal.woff'):
        o=WORK+f'/ttf/{os.path.basename(f)[:-5]}.ttf';os.makedirs(os.path.dirname(o),exist_ok=True)
        t=TTFont(f)
        if not os.path.exists(o): t.flavor=None;t.save(o)
        for c in t.getBestCmap(): m.setdefault(c,o)
    return m
FM=[load('yuji-boku'),load('lxgw-wenkai-tc','700'),load('gowun-batang')];HB=[load('nanum-brush-script'),load('gowun-batang')]
miss=set();cache={}
def font(c,sz,hb):
    for m in (HB if hb else FM):
        if ord(c) in m:
            k=(m[ord(c)],sz)
            if k not in cache: cache[k]=ImageFont.truetype(k[0],sz)
            return cache[k]
    miss.add(c);return ImageFont.load_default(sz)
def ch(im,c,cx,cy,sz,fill,bold=0,sy=1.0):
    hb=0xAC00<=ord(c)<=0xD7A3;f=font(c,int(sz),hb);t=Image.new('L',(int(sz*1.6),)*2);d=ImageDraw.Draw(t);d.text((sz*.8,sz*.8),c,font=f,fill=255,anchor='mm',stroke_width=bold)
    b=t.getbbox()
    if not b: return
    g=t.crop(b);k=min(sz/g.width,sz/g.height,1.25) if not hb else sz*.9/max(g.size);g=g.resize((max(1,int(g.width*k)),max(1,int(g.height*k*sy))),Image.LANCZOS);im.paste(Image.new('RGB',g.size,fill),(int(cx-g.width/2),int(cy-g.height/2)),g)
W=4096;H=4096;atlas=Image.new('RGB',(W,H),(120,110,95));R={};items=[]
def add(k,im):
    if k[:2] in('s:','t:') and k not in('s:崇禮門','s:興仁之門'): im=im.resize((int(im.width*.7),int(im.height*.7)),Image.LANCZOS)
    items.append((k,im))
rng=np.random.default_rng(3)
def grain(im,a=.10):
    n=ndi.gaussian_filter(rng.standard_normal((im.height,im.width)),(1,9));n/=n.std();x=np.asarray(im,'f4')*(1+a*n[...,None]*.5);return Image.fromarray(np.clip(x,0,255).astype('u1'))
def board(t,style='pal'):
    n=len(t);bg,fg,fr=dict(pal=((22,20,20),(228,190,96),(150,44,34)),white=((24,22,22),(236,230,214),(150,44,34)),red=((22,20,20),(236,230,214),(46,96,84)),off=((236,228,206),(24,22,22),(84,58,38)),plain=((60,44,32),(232,224,200),(84,58,38)))[style]
    if t=='崇禮門': w,h=190,480
    elif t=='興仁之門' : w,h=330,330
    else: w,h=min(620,60+n*150),200
    if n>6: w=n*92+60
    im=grain(Image.new('RGB',(w,h),bg),.12);d=ImageDraw.Draw(im);b=16
    for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h)): d.rectangle(r,fill=fr)
    if style!='plain':
        for x in range(b,w-b,22): d.ellipse([x+4,3,x+14,13],fill=(214,170,80));d.ellipse([x+4,h-13,x+14,h-3],fill=(60,120,100))
    if t=='崇禮門':
        for i,c in enumerate(t): ch(im,c,w/2,h*(i+.5)/3+(1-i)*8,126,fg,2)
    elif t=='興仁之門':
        for i,c in enumerate(t): ch(im,c,w*(.72 if i<2 else .28),h*(.29 if i%2==0 else .71),124,fg,2)
    else:
        c0=(w-2*b)/n
        for i,c in enumerate(t): ch(im,c,w-b-c0*(i+.5),h/2,min(c0*.86,134),fg,2)
    return im
seen=set()
for b in B:
    if b[1] and b[1] not in seen: seen.add(b[1]);add('s:'+b[1],board(b[1],'pal' if b[11]=='pal' and b[10]!='x' and b[6]<900 and b[12]=='pal' and b[13] in('throne','gate','res','lib') else 'white'))
for p in PL:
    if p[6] in('office','fort','school','gate','civic','palace') and p[2] not in seen and len(p[2])<=4 and '·' not in p[2]: seen.add(p[2]);add('s:'+p[2],board(p[2],'white' if p[6]=='gate' else 'off'))
def paper(w,h,c=(232,222,196)):
    n=ndi.gaussian_filter(rng.standard_normal((h,w)),30);n/=n.std();f=rng.standard_normal((h,w));f=ndi.gaussian_filter(f,(0,3));x=np.array(c,'f4')*(1+.03*n+.05*f)[...,None];return Image.fromarray(np.clip(x,0,255).astype('u1'))
def vtext(t,w,h,sz,cols=None,fg=(26,22,20),bg=(232,222,196),bold=1,pad=.0):
    im=paper(w,h,bg);cols=cols or [t];n=len(cols)
    for j,c in enumerate(cols):
        m=max(len(q) for q in cols)
        for i,k in enumerate(c):
            if k!=' ': ch(im,k,w-w*(j+.5)/n,h*(pad+(1-2*pad)*(i+.5)/m),sz,fg,bold)
    return im
for k,t in(('ip1','立春大吉'),('ip2','建陽多慶'),('ip3','國泰民安'),('ip4','家給人足')): add(k,vtext(t,110,440,92))
add('yong',vtext('龍',220,220,190));add('ho',vtext('虎',220,220,190))
for k,t in(('ju1','春水滿四澤'),('ju2','夏雲多奇峯'),('ju3','秋月揚明輝'),('ju4','冬嶺秀孤松')): add(k,vtext(t,90,520,78,fg=(236,230,214),bg=(34,44,40)))
add('poem',vtext('',900,420,66,['春水滿四澤','夏雲多奇峯','秋月揚明輝','冬嶺秀孤松','種豆南山下','草盛豆苗稀','晨興理荒穢','帶月荷鋤歸'],pad=.03))
add('page',vtext('',420,300,24,['天地玄黃宇宙洪荒','日月盈昃辰宿列張','寒來暑往秋收冬藏','閏餘成歲律呂調陽','雲騰致雨露結爲霜','金生麗水玉出崑岡','劍號巨闕珠稱夜光','果珍李柰菜重芥薑','海鹹河淡鱗潛羽翔','龍師火帝鳥官人皇'],bold=0,pad=.05))
add('letter',vtext('',360,300,24,['아바님젼샹셔','문안알외옵고','기후평안하오신','문안아옵고져','바라오며이곳은','대되무사하오니','깃브오이다'],bold=0,pad=.05))
add('edict',vtext('',520,380,34,['勸農綸音','王若曰農者天下之大本','凡我八道守令與父老','勸民力本勿失農時','嘉慶五年四月 日'],bold=1,pad=.04))
add('novel',vtext('',150,210,40,['춘향젼'],bg=(196,156,84),pad=.1));add('novel2',vtext('',150,210,40,['홍길동젼'],bg=(196,156,84),pad=.1));add('novel3',vtext('',150,210,40,['심쳥뎐'],bg=(196,156,84),pad=.1))
add('nonmom',vtext('',150,210,50,['論語'],bg=(180,134,66),pad=.1));add('maeng',vtext('',150,210,50,['孟子'],bg=(180,134,66),pad=.1))
add('ju',vtext('酒',150,170,120,bg=(244,226,170)));add('yak',vtext('藥',150,170,120,bg=(240,232,214)))
add('sinwi',vtext('神位',90,260,74,fg=(30,26,22),bg=(150,110,70),pad=.1));add('ga1',vtext('',560,700,58,['大圓覺寺之碑'],bg=(170,166,156),fg=(70,66,60),pad=.05))
for k in('立廛','綿布廛','綿紬廛','紙廛','苧廛','布廛','魚物廛','米廛','鍮器廛','帽子廛','衣廛','床廛'): add('t:'+k,grain(vtext(k,96,300,72,fg=(28,22,18),bg=(176,136,90),pad=.05),.2))
add('tang',vtext('',300,560,40,['周而弗比乃君子之公心','比而弗周寔小人之私意'],bg=(168,164,154),fg=(60,56,52),pad=.04))
for k,c,b in(('yeong','令',(40,60,130)),('su','帥',(196,60,44)),('jang','壯',(210,170,60))): add('f:'+k,vtext(c,200,200,150,fg=(240,232,214) if k!='jang' else (30,26,24),bg=b))
# --- taegeuk door
def taegeuk(n):
    im=Image.new('RGB',(256,256),(146,46,36));y,x=np.mgrid[0:256,0:256]-127.5;r=np.hypot(x,y);a=np.arctan2(y,x);A=np.asarray(im).copy();k=((a+r/100*2.0)%(2*np.pi))/(2*np.pi)*n;C=np.array([(190,40,36),(40,70,150),(226,180,60)][:n]);m=r<104;A[m]=C[np.clip(k[m].astype(int),0,n-1)];A[(r>=104)&(r<112)]=(236,228,208);return Image.fromarray(A)
add('tae3',taegeuk(3));add('tae2',taegeuk(2))
# --- paintings
def obong(w=1400,h=760):
    S=2;im=Image.new('RGB',(w*S,h*S),(38,66,112));d=ImageDraw.Draw(im);Q=w*S;V=h*S
    y=np.linspace(0,1,V)[:,None,None];im=Image.fromarray((np.broadcast_to(np.array([44,72,118])*(1-y)+np.array([96,126,150])*y,(V,Q,3))).astype('u1'));d=ImageDraw.Draw(im)
    d.ellipse([Q*.74,V*.12,Q*.74+V*.17,V*.29],fill=(196,44,34));d.ellipse([Q*.26-V*.17,V*.12,Q*.26,V*.29],fill=(238,234,220))
    def peak(cx,top,wd,c1,c2):
        for k in range(9):
            t=k/9;ww=wd*(1-t*.86);yy=top+(V*.86-top)*(t**1.0)
            pts=[]
            for u in np.linspace(-1,1,60): pts.append((cx+u*wd*(.16+.84*t+.06),(top+(V*.9-top)*t)+abs(u)**1.7*(V*.9-top)*.42-(abs(math.sin(u*9))*V*.016)))
            c=tuple(int(a*(1-t)+b*t) for a,b in zip(c1,c2));d.polygon(pts+[(cx+wd,V),(cx-wd,V)],fill=c);d.line(pts,fill=(222,182,96),width=4)
    peak(Q*.16,V*.44,Q*.17,(40,110,96),(150,96,56));peak(Q*.84,V*.44,Q*.17,(40,110,96),(150,96,56));peak(Q*.32,V*.32,Q*.18,(36,92,120),(160,104,60));peak(Q*.68,V*.32,Q*.18,(36,92,120),(160,104,60));peak(Q*.5,V*.16,Q*.21,(38,104,104),(166,110,64))
    for x in(.41,.59):
        d.polygon([(Q*x-10,V*.5),(Q*x+10,V*.5),(Q*x+34,V*.84),(Q*x-34,V*.84)],fill=(228,234,230))
    d.rectangle([0,V*.82,Q,V],fill=(52,104,128))
    for j in range(6):
        for i in range(-1,44):
            cx=(i+.5*(j%2))*Q/42;cy=V*(.85+j*.028)
            for r,c in((36,(230,234,228)),(30,(56,112,138)),(22,(226,232,226)),(16,(64,124,148))): d.pieslice([cx-r,cy-r,cx+r,cy+r],180,360,fill=c)
    for sx in(.045,.105,.895,.955):
        x=Q*sx;d.line([(x,V*.88),(x+14,V*.6),(x-12,V*.4),(x+8,V*.24)],fill=(170,62,40),width=26)
        for k in range(16):
            a=rng.random();cx=x+(rng.random()-.5)*Q*.09;cy=V*(.18+a*.4);d.ellipse([cx-52,cy-20,cx+52,cy+20],fill=(30,84,58));d.arc([cx-52,cy-20,cx+52,cy+20],180,360,fill=(120,160,90),width=4)
    return im.resize((w,h),Image.LANCZOS)
add('obong',obong())
def ink(w,h,seed):
    r=np.random.default_rng(seed);im=np.asarray(paper(w,h,(226,214,184)),'f4').copy();y=np.arange(h)[:,None]
    for k in range(5):
        n=ndi.gaussian_filter1d(r.standard_normal(w*2),26-k*3)[:w];n=n/n.std();n2=ndi.gaussian_filter1d(r.standard_normal(w),2.5);n2/=n2.std();top=h*(.24+.13*k)-n*h*(.085-.008*k)+n2*2
        dep=np.clip((y-top)/(h*.17),0,1);m=(y>top);tx=ndi.gaussian_filter(r.standard_normal((h,w)),(5,1.2));tx/=tx.std();a=m*(1-dep)*(.30+.12*k)*(1+.28*tx);im*=1-np.clip(a,0,.85)[...,None]*np.array([.86,.88,.92])
        im=np.where((m&(dep>=1))[...,None],im*.4+np.array([226,214,184])*.6,im)
    P=Image.fromarray(np.clip(im,0,255).astype('u1'));d=ImageDraw.Draw(P);x=int(w*r.uniform(.2,.7));yb=int(h*.88)
    d.line([(x,yb),(x+6,yb-60),(x-4,yb-110)],fill=(50,44,38),width=5)
    for _ in range(12): a,b=x+r.uniform(-46,40),yb-r.uniform(60,125);d.ellipse([a-20,b-6,a+20,b+6],fill=(44,50,40))
    return P
for i in range(4): add(f'ink{i}',ink(230,520,20+i))
def peony(seed):
    r=np.random.default_rng(seed);im=paper(230,520,(222,196,140));d=ImageDraw.Draw(im)
    for k in range(7):
        x,y=r.uniform(50,180),60+k*62;d.line([(115,500),(x,y)],fill=(60,84,50),width=4)
        for _ in range(9): a=r.uniform(0,6.28);u,v=x+math.cos(a)*40,y+math.sin(a)*34;d.ellipse([u-17,v-9,u+17,v+9],fill=(52,int(r.uniform(90,126)),66))
        c=[(188,46,52),(226,150,160),(240,226,206),(206,90,60)][int(r.integers(4))]
        for q in range(4):
            for a in np.linspace(0,6.28,9-q): z=26-q*7;d.ellipse([x+math.cos(a)*z-10,y+math.sin(a)*z*.8-9,x+math.cos(a)*z+10,y+math.sin(a)*z*.8+9],fill=tuple(int(min(255,v*(1-.09*(q%2))+q*5)) for v in c))
        d.ellipse([x-6,y-5,x+6,y+5],fill=(226,176,60))
    d.polygon([(0,520),(60,452),(120,486),(180,446),(230,520)],fill=(70,108,120));return im
for i in range(4): add(f'peo{i}',peony(40+i))
def chaek(seed):
    r=np.random.default_rng(seed);im=Image.new('RGB',(230,520),(92,56,38));d=ImageDraw.Draw(im);ys=[0,110,200,320,410,520]
    for j in range(5):
        y0,y1=ys[j]+6,ys[j+1]-6;d.rectangle([8,y0,222,y1],fill=(46,62,84) if (j+seed)%2 else (70,48,40));x=14
        while x<196:
            k=r.random()
            if k<.62:
                w=int(r.uniform(44,80));h=int(r.uniform(.4,.9)*(y1-y0));n=max(2,h//9);c=[(196,164,96),(60,96,140),(150,56,46),(74,120,88),(226,212,176)][int(r.integers(5))]
                for q in range(n): d.rectangle([x+int(r.uniform(0,4)),y1-(q+1)*9,min(x+w,218),y1-q*9-2],fill=tuple(int(v*(.85+.15*(q%2))) for v in c));x+w-9<210 and d.rectangle([x+w-9,y1-(q+1)*9+2,min(x+w,218),y1-q*9-4],fill=(236,228,204))
                x+=w+8
            elif k<.85:
                w=30;c=[(206,222,214),(70,110,170),(190,60,48),(150,176,150)][int(r.integers(4))];d.ellipse([x,y1-40,x+w,y1],fill=c);d.rectangle([x+10,y1-56,x+20,y1-34],fill=c);d.line([(x+15,y1-56),(x+24,y1-78)],fill=(200,90,90),width=3);x+=w+8
            else: d.rectangle([x,y1-24,x+34,y1],fill=(200,150,70));x+=42
    return im
for i in range(4): add(f'cha{i}',chaek(60+i))
for i,c in enumerate('孝悌忠信'):
    im=paper(230,520);ch(im,c,115,190,200,(150,40,34),7);ch(im,c,115,190,196,(30,60,110),2);d=ImageDraw.Draw(im)
    for k in range(5): x,y=40+k*38,400+(k%2)*40;[d.ellipse([x+math.cos(a)*11-8,y+math.sin(a)*11-8,x+math.cos(a)*11+8,y+math.sin(a)*11+8],fill=(200,80,70)) for a in np.linspace(0,6.28,6)]
    add(f'mun{i}',im)
def badge(kind):
    im=Image.new('RGB',(200,200),(34,42,70));d=ImageDraw.Draw(im)
    for _ in range(26): x,y=rng.uniform(0,200),rng.uniform(0,150);c=[(214,130,70),(90,150,130),(226,214,180),(120,80,140)][int(rng.integers(4))];d.ellipse([x-15,y-6,x+15,y+6],fill=c)
    for k in range(9): d.pieslice([k*26-10,160,k*26+22,210],180,360,fill=(80,150,160) if k%2 else (226,220,196))
    if kind=='hak':
        for ox,s in((62,1),(138,-1)):
            d.ellipse([ox-26,78,ox+26,104],fill=(240,236,224));d.line([(ox+20*s,86),(ox+34*s,62),(ox+26*s,46)],fill=(240,236,224),width=7);d.ellipse([ox+26*s-6,40,ox+26*s+6,52],fill=(190,40,36));d.polygon([(ox,86),(ox-30*s,44),(ox-44*s,70)],fill=(240,236,224));d.polygon([(ox-22*s,92),(ox-44*s,104),(ox-20*s,104)],fill=(30,30,34));d.line([(ox-4,102),(ox-10,132)],fill=(40,40,40),width=4)
    else:
        d.ellipse([46,76,150,128],fill=(222,150,60));d.ellipse([124,52,172,98],fill=(226,158,70))
        for k in range(6): d.line([(60+k*14,80),(54+k*14,124)],fill=(40,30,28),width=5)
        for x in(60,84,122,140): d.line([(x,120),(x-4,158)],fill=(222,150,60),width=11)
    d.rectangle([0,0,199,199],outline=(214,170,90),width=7);return im
add('hak',badge('hak'));add('horang',badge('ho'))
def yong():
    im=Image.new('RGB',(240,240),(150,30,34));d=ImageDraw.Draw(im)
    for t in np.linspace(0,1,150): a=t*8.4;r=92*(1-t*.62);x,y=120+math.cos(a)*r,120+math.sin(a)*r;q=13*(1-t*.3)*(.5+min(t*6,1)*.5);d.ellipse([x-q,y-q,x+q,y+q],fill=(226,180,72));d.ellipse([x-q*.4,y-q*.4,x+q*.4,y+q*.4],fill=(188,130,44))
    return im
add('yongbo',yong())
def buddha():
    im=paper(420,420,(150,60,44));d=ImageDraw.Draw(im)
    for x,y,s in((210,200,1.),(90,240,.62),(330,240,.62)):
        d.ellipse([x-92*s,y-130*s,x+92*s,y+70*s],fill=(46,96,82),outline=(222,180,80),width=5);d.ellipse([x-34*s,y-100*s,x+34*s,y-30*s],fill=(232,196,130));d.pieslice([x-36*s,y-106*s,x+36*s,y-40*s],180,360,fill=(34,46,80));d.polygon([(x-74*s,y+90*s),(x,y-40*s),(x+74*s,y+90*s)],fill=(186,54,40));d.ellipse([x-20*s,y+4*s,x+20*s,y+36*s],fill=(232,196,130))
    for k in range(10): d.pieslice([k*44-8,350,k*44+44,430],180,360,fill=(222,140,130),outline=(240,220,190))
    return im
add('buddha',buddha())
# map of the capital, inked from the reconstruction's own data
W0=json.load(open('jongno/data/world.json'))
def citymap(w=1000):
    S=2;im=paper(w*S,w*S,(224,208,168));d=ImageDraw.Draw(im);f=lambda x,z:((x+2350)/5150*w*S,(z+3150)/5700*w*S)
    H=np.load('raw/H.npy');xs=np.arange(w*S)/(w*S)*5150-2350;zs=np.arange(w*S)/(w*S)*5700-3150
    A=np.asarray(im,'f4').copy();hh=ndi.map_coordinates(H,np.meshgrid((zs-W0['z0'])/4,(xs-W0['x0'])/4,indexing='ij'),order=1,mode='nearest');gy,gx=np.gradient(ndi.gaussian_filter(hh,5));s=np.clip(np.hypot(gx,gy)*1.0-.35,0,.9);hs=np.clip((gx*.6+gy)*.9+.3,0,1);A*=1-(s*(.25+.55*hs))[...,None]*np.array([.62,.42,.5]);im=Image.fromarray(np.clip(A,0,255).astype('u1'));d=ImageDraw.Draw(im)
    pr=lambda p:[f(p[i],p[i+1]) for i in range(0,len(p),2)]
    for s_ in W0['streams']: d.line(pr(s_['p']),fill=(70,104,136),width=max(4,int(s_['w'][0]*.36)))
    for r in W0['roads']:
        if r['c']<2 or (r['c']==2 and not any(ch_.isdigit() for ch_ in r['n'])): d.line(pr(r['p']),fill=(176,58,38),width=7 if r['c']==0 else 4)
    p=pr(W0['wall']);d.line(p,fill=(40,34,30),width=11,joint='curve');d.line(p,fill=(214,196,156),width=3)
    for z in('GB','CD','JM','GH'): d.polygon(pr(W0['zones'][z]),outline=(120,40,30),width=5)
    for q in W0['places']:
        if q['id'] in('gyeongbok','changdeok','changgyeong','jongmyo','gyeonghui','sajik','munmyo','bugak','inwang','mongmyeok','naksan','jongnu') or q['cat']=='gate':
            t=q['hj'].split(' ')[0].split('·')[0][:4];x,y=f(q['x'],q['z']);big=q['cat'] in('palace','mountain');sz=44 if big else 27
            if not(20<x<w*S-20 and 20<y<w*S-20): continue
            if not big:
                vx,vy=w-x,w-y;l=math.hypot(vx,vy);x+=vx/l*44;y+=vy/l*44
            for i,c in enumerate(t): ch(im,c,x,y+(i-(len(t)-1)/2)*sz*1.05,sz,(24,20,18),1)
    return im.resize((w,w),Image.LANCZOS)
cm=citymap();cm.save('jongno/tex/map.jpg',quality=86);add('map',cm.resize((700,700),Image.LANCZOS))
# pack
items.sort(key=lambda t:-t[1].height);x=y=rowh=0;pad=6
for k,im in items:
    if x+im.width+pad>W: x=0;y+=rowh+pad;rowh=0
    assert y+im.height<H,('full',k,y)
    ex=Image.new('RGB',(im.width+pad,im.height+pad));ex.paste(im.resize((im.width+pad,im.height+pad)));ex.paste(im,(pad//2,pad//2));atlas.paste(ex,(x,y));R[k]=[x+pad//2,y+pad//2,im.width,im.height];x+=im.width+pad;rowh=max(rowh,im.height)
print('used',y+rowh,'n',len(items),'missing',miss)
Hf=y+rowh+8;Hf=(Hf+255)//256*256;atlas.crop((0,0,W,Hf)).save('jongno/tex/art.jpg',quality=86);R['_']=[W,Hf];json.dump(R,open('jongno/data/art.json','w'),ensure_ascii=False,separators=(',',':'))
atlas.crop((0,0,W,Hf)).resize((1800,int(Hf*1800/W)),Image.LANCZOS).save(WORK+'/a.png')
