import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Boards of Seonggyungwan: Zhu Xi's rules of the White Deer Grotto, names of the new halls, the words of the Tangpyeong stele; tenth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3)
def cols(w,h,L,sz,x0,dx,y0,dy,fg,bg,rim=None,ind=()): # columns from the right
    im=Image.new('RGB',(w*X4,h*X4),bg);d=ImageDraw.Draw(im)
    if rim:d.rectangle([4*X4,4*X4,(w-4)*X4,(h-4)*X4],outline=rim,width=X4)
    for i,t in enumerate(L):
        for j,c in enumerate(t):
            if c!=' ':glyph(im,c,(w-x0-i*dx)*X4,(y0+(j+(1 if i in ind else 0))*dy)*X4,sz*X4,fg)
    return im
RULE=['白鹿洞規','父子有親 君臣有義','夫婦有別 長幼有序 朋友有信','右五教之目 學者學此而已','博學之 審問之 謹思之','明辨之 篤行之 右為學之序','言忠信 行篤敬','懲忿窒慾 遷善改過 右修身之要','正其義不謀其利','明其道不計其功 右處事之要','己所不欲勿施於人','行有不得反求諸己 右接物之要']
def place(k,im,x,y,s=1):
    a=np.asarray((small(im) if s else im).convert('RGB'))[:,:,::-1];h,w=a.shape[:2];o=out[y:y+h,x:x+w];assert o.shape[:2]==(h,w) and o.std((0,1)).max()<12,(k,o.shape,o.std((0,1)));out[y:y+h,x:x+w]=a;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
place('t:rule',cols(348,218,RULE,13.5,28,26.6,20,12.7,(236,230,214),(26,23,22),(150,120,70)),1698,2788)
place('t:tang',cols(124,250,['周而弗比','乃君子之公心','比而弗周','寔小人之私意'],23,24,25.5,26,33,(38,36,34),(196,190,180)),1922,1634)
for i,t in enumerate(('六一閣','享官廳','正錄廳')):place('s:'+t,names(t,110,40),1700+i*114,1892,0)
place('t:myo',cols(150,46,['文','廟','碑'][::1],30,36,38,23,30,(38,36,34),(196,190,180)),1700,1940)
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
r=np.zeros((540,360,3),'u1');r[:226]=out[2784:3010,1688:2048];r[230:490,:]=out[1630:1890,1688:2048];cv2.imwrite(WORK+'/m.png',np.r_[r,out[1888:2000,1688:2048]]);print(list(K))
