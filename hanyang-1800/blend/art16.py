import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# offices between the palaces: name boards of the stables, of their hall, of the merit subjects' portrait house and the halls of the royal clan, a portrait of a merit subject; sixteenth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3);J=json.load(open(ROOT+'/blend/art2.json'));USED={**{k:v for k,v in json.load(open(ROOT+'/blend/art.json')).items() if isinstance(v,list) and len(v)==4},**J}
busy=np.zeros((3010,2048),bool)
for n,(a0,b0,a1,b1) in USED.items():
    x0,x1=sorted((a0*2048,a1*2048));y0,y1=sorted((b0*1036,b1*1036));busy[max(0,int(y0)-2):int(y1)+3,max(0,int(x0)-2):int(x1)+3]=True
g_=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype('f4');sd=np.sqrt(np.maximum(cv2.blur(g_*g_,(9,9))-cv2.blur(g_,(9,9))**2,0));busy|=sd>9
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
def portrait(robe,badge,face,beard,w=100,h=164): # merit subject in black hat and court robe, hands in the sleeves, on a chair with a tiger skin, feet on a stool: how all these portraits were laid out
    s=8;W_,H_=w*s,h*s;im=Image.new('RGB',(W_,H_),(196,172,130));d=ImageDraw.Draw(im);T=lambda P:[(x*W_,y*H_) for x,y in P];g=np.random.default_rng(1623)
    d.rectangle([0,int(.80*H_),W_,H_],fill=(150,60,44)) # patterned carpet
    for i in range(9):
        for j in range(3):x=(i+.5*(j%2))*W_/8.5;y=(.835+.065*j)*H_;r=W_*.028;d.polygon([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],fill=(214,170,86) if (i+j)%2 else (48,78,96))
    d.polygon(T([(.17,.40),(.24,.34),(.30,.80),(.20,.86)]),fill=(58,30,20));d.polygon(T([(.83,.40),(.76,.34),(.70,.80),(.80,.86)]),fill=(58,30,20));d.line(T([(.13,.41),(.30,.38)]),fill=(58,30,20),width=3*s);d.line(T([(.87,.41),(.70,.38)]),fill=(58,30,20),width=3*s)
    d.polygon(T([(.28,.28),(.72,.28),(.76,.42),(.24,.42)]),fill=(206,150,72))
    for x in(.27,.31,.69,.73):d.line(T([(x,.31),(x+.015,.40)]),fill=(50,32,20),width=int(1.6*s))
    d.rectangle(T([(.24,.845),(.76,.90)])[0]+T([(.24,.845),(.76,.90)])[1],fill=(70,36,22)) # footstool
    dk=tuple(int(q*.62) for q in robe);body=[(.50,.245),(.62,.265),(.76,.33),(.86,.47),(.88,.585),(.80,.62),(.80,.80),(.70,.835),(.30,.835),(.20,.80),(.20,.62),(.12,.585),(.14,.47),(.24,.33),(.38,.265)];d.polygon(T(body),fill=robe)
    for a in(.33,.40,.60,.67,.50):d.line(T([(a,.62),(a+(a-.5)*.25,.825)]),fill=dk,width=int(1.3*s))
    d.polygon(T([(.31,.525),(.50,.49),(.69,.525),(.72,.60),(.62,.655),(.50,.63),(.38,.655),(.28,.60)]),fill=tuple(int(q*.86) for q in robe));d.line(T([(.50,.49),(.50,.63)]),fill=dk,width=int(1.6*s))
    for P in([(.24,.35),(.30,.50),(.31,.525)],[(.76,.35),(.70,.50),(.69,.525)],[(.31,.525),(.50,.49),(.69,.525)],[(.28,.60),(.38,.655),(.50,.63),(.62,.655),(.72,.60)]):d.line(T(P),fill=dk,width=int(1.2*s))
    d.ellipse(T([(.12,.455),(.88,.50)])[0]+T([(.12,.455),(.88,.50)])[1],outline=(196,160,70),width=int(1.2*s)) if 0 else d.arc(T([(.20,.42),(.80,.50)])[0]+T([(.20,.42),(.80,.50)])[1],10,170,fill=(206,170,84),width=int(2.2*s)) # belt of office
    x0,y0=T([(.375,.315)])[0];x1,y1=T([(.625,.445)])[0];d.rectangle([x0,y0,x1,y1],fill=badge);d.rectangle([x0,y0,x1,y1],outline=(206,170,84),width=int(1.4*s)) # rank badge: a crane among clouds over waves
    for i in range(6):d.arc([x0+i*(x1-x0)/6,y1-7*s,x0+(i+1)*(x1-x0)/6,y1+3*s],180,360,fill=(120,160,170),width=s)
    cx=(x0+x1)/2;cy=(y0+y1)/2;d.polygon([(cx-9*s,cy-3*s),(cx,cy-1*s),(cx+9*s,cy-4*s),(cx+2*s,cy+4*s),(cx-3*s,cy+4*s)],fill=(236,232,220));d.line([(cx+1*s,cy),(cx+4*s,cy-6*s),(cx+6*s,cy-6*s)],fill=(236,232,220),width=int(1.2*s))
    d.polygon(T([(.42,.245),(.58,.245),(.54,.30),(.46,.30)]),fill=(238,232,216)) # white collar
    d.ellipse(T([(.405,.13),(.595,.262)])[0]+T([(.405,.13),(.595,.262)])[1],fill=face);sh=tuple(int(q*.86) for q in face)
    for x in(.40,.60):d.ellipse(T([(x-.018,.178),(x+.018,.215)])[0]+T([(x-.018,.178),(x+.018,.215)])[1],fill=sh)
    ink=(44,32,26)
    for x in(.457,.543):d.line(T([(x-.028,.174),(x+.026,.170)]),fill=ink,width=int(.9*s));d.line(T([(x-.022,.188),(x+.022,.188)]),fill=ink,width=int(.8*s));q=T([(x,.190)])[0];d.ellipse([q[0]-.7*s,q[1]-.7*s,q[0]+.7*s,q[1]+.7*s],fill=ink)
    d.line(T([(.505,.185),(.514,.213),(.496,.215)]),fill=tuple(int(q*.7) for q in face),width=int(.7*s));d.line(T([(.478,.232),(.522,.232)]),fill=(150,74,60),width=int(1.1*s))
    for i in range(46):a=.452+.096*i/45;d.line(T([(a,.244),(a*.72+.14+g.normal(0,.004),.262+(.045 if abs(a-.5)<.03 else .022)*g.uniform(.6,1.2))]),fill=beard,width=int(.35*s))
    for sg in(1,-1):d.line(T([(.5+sg*.008,.225),(.5+sg*.045,.236)]),fill=beard,width=int(.7*s))
    k=(26,22,24);d.polygon(T([(.395,.160),(.605,.160),(.600,.118),(.565,.112),(.555,.078),(.50,.066),(.445,.078),(.435,.112),(.40,.118)]),fill=k) # samo with its two wings
    for sg in(1,-1):d.ellipse(T([(.5+sg*(.205 if sg>0 else .205)-.095,.128),(.5+sg*.205+.095,.158)])[0]+T([(.5+sg*.205-.095,.128),(.5+sg*.205+.095,.158)])[1],fill=(40,34,36))
    for sg in(1,-1):d.polygon(T([(.5+sg*.10-.055,.825),(.5+sg*.10+.055,.825),(.5+sg*.12+.055,.880),(.5+sg*.12-.055,.880)]),fill=(30,26,26));d.line(T([(.5+sg*.12-.055,.880),(.5+sg*.12+.055,.880)]),fill=(230,224,208),width=int(1.4*s))
    return im.resize((w,h),Image.LANCZOS)
from PIL import ImageDraw
put('g:po0',portrait((44,78,60),(34,44,84),(222,184,146),(60,54,50),72,118)) # there is room for one only: the others are the same sheet turned round and dyed
for t,w,h in(('太僕寺',118,42),('閱淸軒',118,42),('紀功閣',118,42),('敬近堂',118,42),('玉牒堂',100,36)):put('s:'+t,names(t,w,h))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
n=len(K);t=[]
for k,(a,b,c,d) in K.items():q=out[int(b*1036):int(d*1036),int(a*2048):int(c*2048)];t.append(cv2.copyMakeBorder(q,0,130-q.shape[0],0,130-q.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite(WORK+'/m.png',cv2.resize(np.hstack(t),None,fx=1.6,fy=1.6))
