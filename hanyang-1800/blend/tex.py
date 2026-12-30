import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# close-up material sheets for the Blender-built quarter: 4x4 layers of 1024 -> jongno/tex/h_alb.jpg, h_nrm.jpg, h_mis.jpg (r rough, g tint mask, b cavity)
import numpy as np,cv2,os
R=ROOT+'/raw/ph/';S=1024
def rd(n,m,g=False,rot=0):
    a=cv2.imread(f'{R}{n}_{m}_1k.jpg');a=cv2.resize(a,(S,S)) if a.shape[0]!=S else a
    a=a[:,:,::-1].astype(np.float32)/255
    if rot:a=np.rot90(a).copy()
    return a.mean(2) if g else a
def nor(n,rot=0,k=1.):
    a=rd(n,'nor_gl')*2-1
    if rot:a=np.rot90(a).copy();x,y=a[...,0].copy(),a[...,1].copy();a[...,0]=-y;a[...,1]=x
    return a[...,:2]*k
def h2n(h,k):  # height (metres-ish) to normal, wrapping
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(1+dx*dx+dy*dy);return np.stack([-dx/l,dy/l],-1)
rg=np.random.default_rng(5)
def noise(f,o=4,seed=0,ax=1.,ay=1.):  # tileable fractal noise 0..1 by filtering in frequency space
    r=np.random.default_rng(seed);w=np.fft.fft2(r.standard_normal((S,S)));fy=np.fft.fftfreq(S)[:,None]*S*ay;fx=np.fft.fftfreq(S)[None]*S*ax;q=np.sqrt(fx*fx+fy*fy)
    g=np.where(q>0,1/np.maximum(q,1)**1.6,0)*(q>=f*.6)*np.exp(-(q/(f*2.**o))**2);n=np.real(np.fft.ifft2(w*g));n=(n-n.mean())/n.std();return np.clip(n*.2+.5,0,1).astype(np.float32)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,t:np.asarray(a)*(1-t[...,None])+np.asarray(b)*t[...,None]
lum=lambda a:a@np.array([.3,.6,.1],np.float32)
def flat(a,r=90):  # remove large scale brightness, keep mean
    l=lum(a);b=cv2.GaussianBlur(np.tile(l,(3,3)),(0,0),r)[S:2*S,S:2*S];return a*(b.mean()/b)[...,None]
def tone(a,rgb,con=1.,sat=.35): # recolour: keep the scan's contrast, set mean colour (srgb)
    a=flat(a);l=lum(a);m=l.mean();d=(l/m-1)*con;c=(a-l[...,None])*sat;return np.clip(np.asarray(rgb)*(1+d)[...,None]+c-c.mean((0,1)),0,1)
A=np.zeros((S*4,S*4,3),np.float32);N=np.full((S*4,S*4,3),.5,np.float32);M=np.ones((S*4,S*4,3),np.float32)
def put(i,a,n,r,mask=None,cav=None):
    y,x=i//4*S,i%4*S;A[y:y+S,x:x+S]=a;N[y:y+S,x:x+S,:2]=np.clip(n*.5+.5,0,1);N[y:y+S,x:x+S,2]=1;M[y:y+S,x:x+S,0]=np.clip(r,0.03,1)
    if mask is not None:M[y:y+S,x:x+S,1]=mask
    if cav is not None:M[y:y+S,x:x+S,2]=cav
# 0 fired clay tile: smoke-grey, pores, lichen
c=tone(rd('concrete_wall_007','diff'),(.40,.41,.42),1.25,.25);li=sst(.60,.72,noise(5,5,1))*sst(.42,.6,noise(40,3,2));c=mix(c,(.52,.53,.47),li*.30);sm=sst(.45,.9,noise(9,4,3));c=c*(1-.13*sm[...,None]);p=noise(90,2,4);h=-sst(.72,.8,p)*1.2+noise(24,5,5)*1.5
put(0,c,nor('concrete_wall_007',k=1.2)+h2n(h,.35),.70+.18*li+.1*noise(20,3,6)-.10*sm)
# 1 hewn timber, grey-brown
w=rd('rough_wood','diff');w=flat(w);put(1,tone(w,(.50,.42,.335),1.15,.3),nor('rough_wood',k=1.1),rd('rough_wood','rough',1)*.9+.08)
# 2 worn floor boards
w=rd('old_wood_floor','diff',rot=1);put(2,tone(w,(.50,.39,.28),1.1,.3),nor('old_wood_floor',1,1.1),rd('old_wood_floor','rough',1,1)*.75+.02)
# 3 fine furniture wood
w=rd('wood_table_worn','diff',rot=1);put(3,tone(w,(.52,.41,.30),.55,.25),nor('wood_table_worn',1),rd('wood_table_worn','rough',1,1)*.9)
# 4 mineral paint on timber, chalky, worn to the wood along the grain; mask says where the tint applies
g=lum(flat(rd('wood_peeling_paint_weathered','diff',rot=1)));g=(g-g.mean())/g.std();t=noise(4,4,9);pe=sst(1.45,2.0,g+(t-.5)*3.2);crk=sst(.62,.7,noise(60,3,10,ax=1,ay=.12))
wd=tone(rd('rough_wood','diff'),(.42,.35,.28),1.2,.3);pt=np.ones((S,S,3),np.float32)*(.86+.05*(noise(12,5,11)-.5)*2+.12*(noise(50,3,12,1,.1)-.5))[...,None];pt*=(1-.35*crk)[...,None]
hh=cv2.GaussianBlur(1-pe,(0,0),1.2)*1.5
put(4,mix(pt,wd,pe),nor('rough_wood',k=.75)+h2n(hh,.8),.72+.2*pe+.08*noise(12,4,13),1-pe,1-.3*crk)
# 5 dressed granite: feldspar, quartz and mica specks, pick marks
b=tone(rd('rock_boulder_dry','diff'),(.62,.60,.565),.55,.3);sp=noise(230,1.2,20);s2=noise(190,1.2,21);b=mix(b,(.22,.215,.21),sst(.66,.74,sp)*.75);b=mix(b,(.80,.77,.72),sst(.64,.74,s2)*.6);b=mix(b,(.68,.56,.47),sst(.70,.8,noise(120,1.5,22))*.35)
b=b*(1-.09*sst(.45,.9,noise(9,5,23)))[...,None];pk=noise(70,2,24);put(5,b,nor('rock_boulder_dry',k=.7)+h2n(pk*2.2+noise(16,5,25)*1.5,.5),.80+.12*noise(9,4,26)-.18*sst(.66,.74,sp))
# 6 lime plaster, hairline cracks, water stains
b=tone(rd('white_plaster_02','diff'),(.80,.765,.69),.8,.5);st=sst(.40,.95,noise(8,5,30));b=b*mix((1,1,1),(.86,.82,.74),st*.6);v=np.abs(noise(6,5,31)-.5);ck=1-sst(.0,.006,v);ck*=sst(.5,.62,noise(4,3,32));b*=(1-.45*ck)[...,None]
put(6,b,nor('white_plaster_02',k=1.3)+h2n(noise(14,5,33)*2.-ck*1.0,.6),.90+0*ck)
# 7 earth plaster with chopped straw
b=tone(rd('clay_plaster','diff'),(.62,.50,.355),1.2,.4);im=np.zeros((S,S),np.float32)
for _ in range(1500):
    x,y=rg.integers(0,S,2);a=rg.random()*3.14;l=rg.uniform(8,34);q=(int(x+l*np.cos(a)),int(y+l*np.sin(a)));cv2.line(im,(int(x),int(y)),q,float(rg.uniform(.4,1)),1,cv2.LINE_AA)
b=mix(b,(.78,.68,.46),im*.7);put(7,b,nor('clay_plaster',k=1.4)+h2n(noise(12,5,40)*3+im*.8,.6),.95+0*im)
# 8 mulberry paper: long fibres
im=np.zeros((S,S),np.float32)
for _ in range(900):
    x,y=rg.integers(0,S,2);a=rg.random()*6.28;pts=[]
    for k in range(9):pts.append((int(x),int(y)));a+=rg.normal()*.35;x+=np.cos(a)*14;y+=np.sin(a)*14
    cv2.polylines(im,[np.array(pts)],False,float(rg.uniform(.15,.6)),1,cv2.LINE_AA)
b=np.ones((S,S,3),np.float32)*np.array([.90,.87,.79])*(.97+.03*(noise(9,5,50)-.5)*2)[...,None];b=b*(1-.10*im)[...,None];put(8,b,h2n(im*.7+noise(20,5,51),.35),.82+0*im)
# 9 stony earth  10 trodden earth
T=(.665,.565,.44);put(9,tone(rd('brown_mud_dry','diff'),T,.95,.35),nor('brown_mud_dry',k=1.),rd('brown_mud_dry','rough',1)*.5+.48)
b=tone(rd('gravelly_sand','diff'),(.69,.595,.47),1.1,.35);b=b*(1+.08*(noise(9,5,60)-.5)*2)[...,None];put(10,b,nor('gravelly_sand',k=1.5)+h2n(noise(10,5,61)*2.2,.5),.93+0*im)
# 11 rush mat: warp cords every 8 cm over fine wefts (tile = 0.64 m)
y,x=np.mgrid[0:S,0:S].astype(np.float32);k=x*96/S;ph=(np.floor(y*16/S)%2)*.5;row=np.sin((k+ph)*np.pi)**2;cord=np.exp(-((y*8/S%1-.5)/.07)**2);r=np.repeat(rg.uniform(.82,1.1,96),S//96+1)[:S][None]
b=np.array([.76,.65,.42])*(row*.4+.62)[...,None]*r[...,None]*(1+.2*(noise(60,3,70,1,.05)-.5))[...,None];b=mix(b,(.55,.44,.27),cord*.5);put(11,b,h2n(row*1.4+cord*1.6,1.),.80+0*im,None,row*.5+.5)
# 12 woven cloth (white; take colour from the tint)
a=lum(flat(rd('rough_linen','diff')));a=a/a.mean();b=np.ones((S,S,3),np.float32)*(.86*(1+(a-1)*1.6))[...,None];put(12,np.clip(b,0,1),nor('rough_linen',k=1.2),.93+0*im)
# 13 cast bronze, dark patina, verdigris
b=tone(rd('metal_plate_02','diff'),(.27,.245,.20),1.3,.3);vg=sst(.58,.74,noise(5,6,80))*sst(.35,.6,noise(30,4,81));b=mix(b,(.30,.43,.36),vg*.45);put(13,b,h2n(noise(10,6,82)*1.6,.5),.46+.35*vg+.12*noise(20,4,83))
# 14 field stone
put(14,tone(rd('rock_boulder_dry','diff'),(.56,.52,.45),1.1,.5),nor('rock_boulder_dry',k=1.2),rd('rock_boulder_dry','rough',1)*.6+.38)
# 15 lacquer / glazed ware / smooth skin of things: colour from tint
n=noise(6,6,90);scr=noise(80,2,91,.05,1);put(15,np.ones((S,S,3),np.float32)*(.88+.025*(n-.5)*2)[...,None],h2n(n*.6,.4),.30+.18*n+.10*sst(.6,.7,scr))
for n,a,q in(('alb',A,90),('nrm',N,90),('mis',M,84)):cv2.imwrite(ROOT+f'/jongno/tex/h_{n}.jpg',(np.clip(a,0,1)*255+.5).astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,q]);print(n,os.path.getsize(ROOT+f'/jongno/tex/h_{n}.jpg')//1000,'kB')
cv2.imwrite(WORK+'/m.png',cv2.resize((np.clip(A,0,1)*255).astype(np.uint8)[:,:,::-1],(1400,1400),interpolation=cv2.INTER_AREA))
