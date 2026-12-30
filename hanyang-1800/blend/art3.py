import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# rear garden: name boards, dragon ceiling and plaque; third part of tex/h_art.jpg (v 2..2.5) -> blend/art2.json
import sys,re,json,math;src=open(ROOT+'/blend/art2.py').read().split('\n')
cut=[i for i,l in enumerate(src) if l.startswith('# rank stones')][0];end=[i for i,l in enumerate(src) if l.startswith('def badge')][0]
i32=[i for i,l in enumerate(src) if l.startswith('def pt(')][0]
exec('\n'.join(src[:cut]+src[i32:end]).replace('W,H=2048,1036','W,H=2048,518'))
def put(n,x,y,im):
    assert x+im.width<=W and y+im.height<=H,(n,x,y,im.size);AT.paste(im.convert('RGB'),(x,y));w,h=im.size;K[n]=[(x+1.5)/W,2+(y+1.5)/1036,(x+w-1.5)/W,2+(y+h-1.5)/1036]
def names(t,w=250,h=80,bg=(22,20,20),fg=(236,230,214),rim=(150,44,34)):
    im,d=big(w,h,bg);s=X4;b=7
    for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h)):d.rectangle([q*s for q in r],fill=rim)
    for i,c in enumerate(t):glyph(im,c,(w-b-(w-2*b)/len(t)*(i+.5))*s,h/2*s,min(54,(w-20)/len(t)*.86)*s,fg)
    return small(im)
def dragon(d,s,f,c1,c2,fin): # long body coiling round the jewel, head toward it
    P=[(r*math.cos(a),r*math.sin(a)) for a,r in((math.radians(t),R_) for t,R_ in((-20,.44),(15,.60),(50,.66),(85,.60),(115,.72),(142,.62),(165,.76)))];cx=cy=256*X4
    Q=curve(P,16) if 0 else P
    ribbon(d,P,[.05,.075,.085,.08,.07,.05,.012],c2,cx,cy,s,1,0 if f>0 else math.pi);ribbon(d,P,[.036,.058,.066,.062,.052,.036,.004],c1,cx,cy,s,1,0 if f>0 else math.pi)
    pp=[(q[0],q[1]) for q in P];sg=1 if f>0 else -1;T=lambda x,y:(cx+sg*x*s,cy+sg*y*s)
    # scales and back fin along the body
    n=60
    for i in range(n):
        u=i/(n-1)*(len(P)-1);k=min(int(u),len(P)-2);w=u-k;a0,a1=[(-20,15,50,85,115,142,165)[j] for j in(k,k+1)];r0,r1=[(.44,.60,.66,.60,.72,.62,.76)[j] for j in(k,k+1)];a=math.radians(a0+(a1-a0)*w);r=r0+(r1-r0)*w;x,y=T(r*math.cos(a),r*math.sin(a));z=s*.030*(1-u/len(P)*.6);d.arc([x-z,y-z,x+z,y+z],math.degrees(a)+(0 if f>0 else 180)+30,math.degrees(a)+(0 if f>0 else 180)+230,fill=c2,width=max(2,int(s*.007)));o=(.075 if u<4 else .05);x1,y1=T((r+o)*math.cos(a),(r+o)*math.sin(a));x2,y2=T((r+o+.045)*math.cos(a+.05),(r+o+.045)*math.sin(a+.05));x3,y3=T((r+o)*math.cos(a+.045),(r+o)*math.sin(a+.045));d.polygon([(x1,y1),(x2,y2),(x3,y3)],fill=fin)
    for a,r in((38,.60),(72,.60),(122,.64),(138,.62)): # legs with claws
        for sd in(1,):
            a_=math.radians(a);b=(r*math.cos(a_),r*math.sin(a_));e=((r-.20)*math.cos(a_+.12),(r-.20)*math.sin(a_+.12));p,q=T(*b),T(*e);d.line([p,q],fill=c1,width=int(s*.05))
            for t in(-.5,-.2,.1,.4,.7):g=T(e[0]-math.cos(a_+t)*.09,e[1]-math.sin(a_+t)*.09);d.line([q,g],fill=c2,width=int(s*.014))
    hx_,hy_=P[0];H_=lambda u,v:T(hx_+u*-.26*1+v*.10,hy_+u*-.05-v*.16) # head: snout toward the jewel
    d.polygon([H_(-.35,-.6),H_(.1,-.75),H_(.6,-.55),H_(1.,-.25),H_(1.,.05),H_(.55,.05),H_(.95,.30),H_(.55,.45),H_(-.1,.6),H_(-.45,.3)],fill=c1,outline=c2);x,y=H_(.25,-.30);z=s*.026;d.ellipse([x-z,y-z,x+z,y+z],fill=(245,240,225));z*=.5;d.ellipse([x-z,y-z,x+z,y+z],fill=(15,12,10))
    for v in(-.9,-1.3):d.line([H_(-.1,-.6),H_(-.6,v-.2),H_(-1.1,v-.5)],fill=(226,214,180),width=int(s*.018)) # antlers
    for v in(.1,-.3,.5):d.line([H_(-.4,.0),H_(-.9,v),H_(-1.3,v*1.5)],fill=fin,width=int(s*.016)) # mane
    for v in(-.6,.5):d.line([H_(.95,-.1),H_(1.25,v*.6),H_(1.2,v*1.6)],fill=(226,214,180),width=int(s*.010))
def dragons():
    n=512;im,d=big(n,n,hx('#2c5a72'));s=X4
    for i in range(26):a=i*2.399;r=34+44*math.sqrt(i);cloud(d,(256+r*math.cos(a))*s,(256+r*math.sin(a))*s,22*s,[(206,120,84),(120,170,158),(226,210,172)][i%3],Wh,1 if i%2 else -1)
    dragon(d,300*s,1,(212,164,58),(120,74,24),(196,72,44));dragon(d,300*s,-1,(66,120,168),(24,50,84),(110,176,150))
    for r,c in((46,(240,190,90)),(36,(206,60,40)),(24,(250,232,190))):d.ellipse([(256-r)*s,(256-r)*s,(256+r)*s,(256+r)*s],fill=c)
    return small(im)
put('dragon',0,0,dragons())
for i,t in enumerate('奎章閣 喜雨亭 千石亭 魚水堂 籠山亭 閱古觀 皆有窩'.split()):put('s:'+t,516+(i%4)*254,(i//4)*84,names(t))
st=stone(250,80,(186,178,164));im=st.resize((1000,320),Image.LANCZOS)
for i,c in enumerate('不老門'):glyph(im,c,(250-83.3*(i+.5))*4,160,62*4,(62,56,50))
put('s:不老門',516+3*254,84,im.resize((250,80),Image.LANCZOS))
T_='萬川明月主人翁曰有太極而後有陰陽故羲繇以陰陽而明理有陰陽而後有五行故禹範以五行而晰治觀乎水與月之象而悟契於太極陰陽五行之理焉月一也水之類萬也以水而受月前川月也後川亦月也月之數與川同川之有萬月亦如之若其在天之月則固一而已矣'
w,h=1012,300;im,d=big(w,h,(32,26,22));b=8;s=X4 # only the opening of the text is shown
for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h)):d.rectangle([q*s for q in r],fill=(60,96,80))
R_=9;C_=-(-(len(T_))//R_);cw=(w-2*b-16)/C_;ch=(h-2*b-10)/R_
for i,c in enumerate(T_):glyph(im,c,(w-b-8-cw*(i//R_+.5))*s,(b+5+ch*(i%R_+.5))*s,min(cw,ch)*.84*s,(232,222,196))
put('jaseo',516,172,small(im))
import cv2;P=ROOT+'/jongno/tex/h_art.jpg';old=cv2.imread(P)[:2072];assert old.shape==(2072,2048,3);cv2.imwrite(P,np.vstack([old,np.asarray(AT)[:,:,::-1]]),[cv2.IMWRITE_JPEG_QUALITY,93]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'),ensure_ascii=False);AT.save(WORK+'/m.png');print(sorted(K))
