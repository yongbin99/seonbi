# Shrines and altars outside the walls as in early summer 1800: Dongmyo and Nammyo, the shrines of the Chinese general Guan Yu east and south of the city; Seonnongdan with the king's own field; Seonjamdan, the altar of silk. build(kind, lod). Front of every model is +z.
# Recorded: Dongmyo's hall of five bays by six with its narrow passage inside three brick walls, the two roofs, the statues with their places, dress and sizes; its side halls of five by three with wall paintings and a stele room; the king's tent platform of three and two courses. Nammyo's hall of three by four with a front hall, two gabled roofs one behind the other and blue tiles; side halls of eight bays with a raised stele house of two; the closed brick wall. The altars' measures (23 feet square, 2 feet 7 high).
# Guessed: all heights and widths in metres, brackets and furniture, the text on the stele below its heading (made up), the platforms at the royal field, the frame for silkworms.
# The remaining buildings are models of older areas, used again.
from bukbu import *
import bukbu as Nb,sajik as Sj,huwon as Hw,huwon as Hu
import lib as Li
ST_=np.load(ROOT+'/blend/stat.npz');ST_={k:ST_[k].astype(float if k[-1]!='t' else np.int64) for k in ST_.files}
_t=ST_['jun_hem_t'];ST_['jun_hem_t']=_t[ST_['jun_hem_p'][_t][:,:,1].max(1)<1.52] # without the strings and the brim of the hat
G_=(GLAZE,'#c8962e');GDK=(FINE,'#8c7038');EYE=dict(guan=(1.205,.045),jun=(1.595,.03),off=(1.58,.025),eun=(1.565,.03),maid=(1.475,.03)) # height of the eyes and depth of the middle of the head
def stat(m,k,x,y,z,s,a=0,col={},skin=None,mir=False,skip=(),gold=False,scale=None): # one painted clay figure. col: colours of top (coat), low (trousers or skirt), hem (collar, lining), shoe; skin: multiplies the painted face
    m.push(x,y,z,a);f=np.array([-1 if mir else 1,1,1.])
    for q in('top','low','hem','shoe','head','hand','eye'):
        n_='%s_%s_'%(k,q)
        if n_+'p' not in ST_ or q in skip:continue
        p,n,c,t=[ST_[n_+j] for j in'pnct'];p=p*s*f;n=n*f;u=np.c_[p[:,0]+p[:,2]*.6,p[:,1]]/1.4
        if gold:tn=np.tile(lin(G_[1]),(len(p),1))*(.8+.2*np.clip(n[:,1:2]+.6,0,1));mt=G_
        elif q in('head','hand','eye'):
            b=np.array(lin(skin)) if skin else np.ones(3);tn=c*b if q!='eye' else c;mt=(LIME,'#ffffff')
        else:tn=np.tile(lin(col.get(q,'#ffffff')),(len(p),1)) if q in col else np.minimum(c,1);tn=tn*np.random.default_rng(len(p)).uniform(.93,1.05,(len(p),1));mt=(LIME,'#ffffff')
        m.add(p,n,u,t,mt,tint=tn,raw=True)
    if scale and not m.lod: # rows of scales over the coat, between two heights
        p,n=ST_[k+'_top_p'],ST_[k+'_top_n'];y0,y1,xm,c=scale;rg=np.random.default_rng(7);ok=(p[:,1]>y0)&(p[:,1]<y1)&(np.abs(p[:,0])<xm);i=np.where(ok)[0];O=[];T=[];used=[]
        for j in rg.permutation(i):
            q=p[j]
            if used and np.min(np.linalg.norm(np.array(used)-q,axis=1))<.0235:continue
            used.append(q);d=n[j]/np.linalg.norm(n[j]);X_=np.cross([0,1,0],d);X_/=np.linalg.norm(X_)+1e-9;Y=np.cross(d,X_);O.append((q+d*.004)*s*f);T.append(np.stack([X_*f*f[0],Y*f,d*f],1)*s)
        m.scatter(proto(lambda q:q.poly([(-.019,.018),(-.019,-.008),(-.010,-.020),(0,-.024),(.010,-.020),(.019,-.008),(.019,.018)],.006,(FINE,'#ffffff'),.002),'lamel'),np.array(T),np.array(O),tint=.15,cols=[lin(c)]*len(O))
    m.pop()
def headf(m,k,x,y,z,s,a=0): # frame at the middle of the head, in units of the figure
    h,d=EYE[k];m.push(x,y,z,a,R=rotm(a)*s);m.push(0,h,d)
BKH=(FINE,'#141214');HAIR=(FINE,'#17120f')
def beard(m,n,L,w,seed,c=HAIR,curl=0): # tapering strands from the chin
    if m.lod:return
    r=np.random.default_rng(seed)
    for i in range(n):
        u=(i/(n-1)*2-1) if n>1 else 0;x=u*w;l=L*(1-.45*abs(u)**1.5)*r.uniform(.85,1.05);t=np.linspace(0,1,7);m.tube(np.c_[x*(1-.45*t)+curl*np.sin(t*7+i)*.012,-.085+.02*abs(u)-l*t,.088-.02*u*u+.045*np.sin(t*2.2)*(1-.5*abs(u))],[.013,.013,.011,.009,.007,.005,.001],c,6)
def cap_(m,c,h=.13,back=.24,mt=None): # head cloth: close cap, knot in front, two tails behind
    k=mt or (LIME,c);m.lathe([(.098,.028),(.104,.05),(.104,.085),(.09,h),(.055,h+.035),(0,h+.045)],k,18,0,0,-.012);m.lathe([(.102,.020),(.110,.028),(.110,.050),(.102,.056)],G_ if not mt else mt,18,0,0,-.012);[m.tube([[s*.035,.05,-.10],[s*.055,-.05,-.135],[s*.065,-back,-.12]],[.03,.034,.026],k,7) for s in(1,-1)];m.lathe([(0,.0),(.022,.012),(.026,.03),(.015,.045),(0,.05)],G_,10,0,.03,.09)
def futou(m,c=BKH,ears=1): # black gauze hat with a raised back; long flaps to the sides
    m.lathe([(.094,.03),(.098,.05),(.095,.10),(.080,.125),(0,.13)],c,18,0,0,-.005);m.box(-.066,.10,-.09,.066,.19,-.02,c,.02,.1)
    for s in(1,-1):
        if ears:m.push(s*.085,.10,-.085,0,0,s*-.06);m.box(min(0,s*.24),-.022,-.004,max(0,s*.24),.022,.004,c,.003,.2);m.pop()
        else:m.tube([[s*.05,.10,-.09],[s*.10,.03,-.12],[s*.105,-.06,-.115]],[.014,.018,.012],c,6)
# ---- the statues. Dongmyo: gilt bronze, about 1600; attendants of clay, painted
def dchair(m,x,z,y): # high chair, dark red, dragon heads of gilt wood at the arms and the corners of the back
    m.push(x,y,z);w=.92;d=.62;h=.80;m.box(-w,0,-d,w,.12,d+.5,RL,.02);[m.box(-w+.05,.12,s*d*.82-.05,w-.05,h-.10,s*d*.82+.05,RL,.01,.6) for s in(1,-1)];m.box(-w,h-.10,-d,w,h,d,RL,.02);m.push(0,0,d*.82+.052);strip(m,-w+.1,w-.1,.2,h-.16,0,'gild',1.0);m.pop()
    for s in(1,-1):
        m.box(s*w-.05,h,-d,s*w+.05,h+1.30,-d+.10,RL,.012);m.tube([[s*w,h+.42,-d+.05],[s*w,h+.46,0],[s*w,h+.40,d-.04]],.05,RL,10);m.box(s*w-.04,h,d-.10,s*w+.04,h+.40,d-.02,RL,.012);dhead(m,s*w,h+.44,d+.06,0,.19);dhead(m,s*(w+.10),h+1.34,-d+.05,s*PI/2,.20)
    m.box(-w,h+1.10,-d+.01,w,h+1.30,-d+.09,RL,.02,.6,ax=0);m.box(-w+.1,h,-d+.03,w-.1,h+1.10,-d+.07,(CLOTH,'#b8862c'),.004,.4);m.solid(-w,-d,w,d+.5,-1,2);m.pop()
def dhead(m,x,y,z,a,s): # small carved head of a dragon: snout, horns, mane
    if m.lod:return
    m.push(x,y,z,a,R=rotm(a)*s);p=G_;m.tube([[0,-.2,-.8],[0,.1,-.4],[0,.2,0]],[.20,.27,.30],p,9);m.lathe([(0,-.32),(.28,-.24),(.34,0),(.28,.24),(0,.32)],p,12,0,.22,0);m.box(-.20,.10,.10,.20,.30,.66,p,.06,.2);m.box(-.17,-.10,.08,.17,.04,.56,p,.05,.2);m.box(-.14,.03,.12,.14,.10,.50,(PAINT,'#8a2418'),.01);m.lathe([(0,0),(.09,.02),(.08,.10),(0,.13)],p,8,0,.28,.55)
    for q in(1,-1):m.lathe([(0,-.07),(.07,0),(0,.07)],(GLAZE,'#141010'),8,q*.19,.34,.14);m.tube([[q*.14,.42,-.05],[q*.24,.70,-.30],[q*.20,.86,-.62]],[.06,.045,.01],p,6);m.tube([[q*.28,.12,-.1],[q*.46,.10,-.34],[q*.52,.24,-.60]],[.08,.06,.01],p,6);m.tube([[q*.16,.12,.60],[q*.34,.06,.80],[q*.42,.18,.94]],[.022,.016,.005],p,5)
    m.pop()
def guan(m,x,y,z,s,gold): # the lord himself on his chair
    dchair(m,x,z-.02,y);q=(x,y+.10,z-.06,s)
    stat(m,'guan',*q,0,dict(top='#2f6a48',low='#8a2a22',hem='#c8a24e',shoe='#1c181a'),skin='#c0533a' if not gold else None,gold=gold);b=G_ if gold else None
    if m.lod:return
    headf(m,'guan',*q);cap_(m,'#2f6a48',.15,.30,b);beard(m,9,.44,.055,5,(BRONZE,'#1c1612') if gold else HAIR);m.pop();m.pop()
def zhou(m,x,y,z,s,a): # Zhou Cang: dark face, pointed helmet with a red tassel, blue coat over armour, the great halberd in his hand
    q=(x,y,z,s,a);stat(m,'jun',*q,dict(top='#28486e',low='#7a2c22',hem='#b03a2c',shoe='#1a1618'),skin='#8a5a40',scale=(.55,1.02,.21,'#a08850'))
    if m.lod:return
    headf(m,'jun',*q);m.lathe([(.112,.01),(.118,.03),(.108,.06),(.085,.13),(.045,.21),(.014,.27),(0,.28)],GDK,18,0,0,-.01);m.lathe([(.0,.27),(.03,.30),(.05,.36),(.02,.42),(0,.43)],(CLOTH,'#b42a1e'),10,0,0,-.01);[m.box(-.10*(t>0)-.022,-.13,-.10,-.10*(t>0)+.022,.02,.0,GDK,.008) if 0 else m.box(t*.095-.012,-.10,-.08,t*.095+.012,.02,.03,GDK,.008) for t in(1,-1)];beard(m,13,.16,.075,8,curl=1);m.pop();m.pop()
    m.push(x,y,z,a);X_,Z_=-.24*s,.47*s;m.tube([[X_,-.0,Z_],[X_,2.62,Z_]],.030,(PAINT,'#8a2418'),10,seg=.8);m.lathe([(0,0),(.03,.04),(.04,.14),(.032,.16),(0,.17)],GDK,10,X_,-.02,Z_);dhead(m,X_,2.70,Z_-.02,0,.15);m.push(X_,2.62,Z_,PI/2);m.poly(smoothpoly([(-.03,0),(.03,0),(.05,.10),(.16,.22),(.22,.42),(.20,.62),(.10,.82),(-.02,.90),(-.02,.70),(-.10,.62),(-.03,.54),(-.045,.2)],2),.022,(BRONZE,'#c8ccc8'),.007);m.pop();m.pop()
def wang(m,x,y,z,s,a): # Wang Fu: official's hat, green robe with a square badge, a smile
    q=(x,y,z,s,a);stat(m,'off',*q,dict(top='#3a7a50',low='#1c191c',hem='#d8d0b8',shoe='#1a1618'),skin='#d8a070')
    if m.lod:return
    headf(m,'off',*q);futou(m);beard(m,7,.20,.045,11);m.pop();m.pop();m.push(x,y,z,a);m.push(0,1.17*s,.238*s,0,-.10);art(m,[-.20,-.20,0],[.20,-.20,0],[.20,.20,0],[-.20,.20,0],'crane1',seg=.2);m.pop();[m.box(-.24*s,.90*s,q-.02,.24*s,.95*s,q+.02,G_,.006) if 0 else None for q in(0,)];m.pop()
def ping(m,x,y,z,s,a): # Guan Ping: pale coat, cloth cap whose points stand up like the ears of a hare, hands before him under a blue cloth
    q=(x,y,z,s,a);stat(m,'eun',*q,dict(top='#d8cfb4',low='#e4ded0',hem='#9a3a30',shoe='#1a1618'),skin='#e8c09a')
    if m.lod:return
    headf(m,'eun',*q);cap_(m,'#7a4a34',.11,.16);[m.tube([[t*.04,.10,-.02],[t*.055,.20,-.03],[t*.03,.27,-.02]],[.022,.028,.006],(LIME,'#7a4a34'),8) for t in(1,-1)];m.pop();m.pop()
    m.push(x,y,z,a);n=9;P=np.array([[(u*.15*s,(1.00-.30*v)*s,(.29+.02*math.cos(u*2.6)-.035*v+.012*math.sin(u*9)*v)*s) for v in np.linspace(0,1,6)] for u in np.linspace(-1,1,n)]);U=P[...,[0,1]]/.8;m.grid(P,U,(LIME,'#345a86'));m.grid(P-[0,0,.006],U,(LIME,'#345a86'),flip=True);m.pop()
def zhao(m,x,y,z,s,a): # Zhao Lei: fierce, three-horned crown, red coat, gilt scales, the three-pointed spear
    q=(x,y,z,s,a);stat(m,'jun',*q,dict(top='#a8301e',low='#2c3a5a',hem='#c8a24e',shoe='#1a1618'),skin='#b06a48',mir=True,scale=(.50,1.36,.19,'#d2a040'))
    if m.lod:return
    headf(m,'jun',*q);m.lathe([(.108,.02),(.116,.05),(.100,.10),(.06,.13),(0,.14)],G_,18,0,0,-.01);[m.tube([[t*.07,.09,.03],[t*.12,.18,.04],[t*.09,.27,.03]],[.022,.018,.003],G_,8) for t in(1,0,-1)];beard(m,15,.13,.085,9,curl=1.4);m.pop();m.pop()
    m.push(x,y,z,a);X_,Z_=.24*s,.47*s;m.tube([[X_,0,Z_],[X_,2.72,Z_]],.026,(PAINT,'#8a2418'),10,seg=.8);m.lathe([(.026,2.62),(.07,2.52),(.05,2.40),(.026,2.44)],(CLOTH,'#b42a1e'),12,X_,0,Z_);k=(BRONZE,'#c8ccc8');m.push(X_,2.72,Z_);m.poly([(-.022,0),(.022,0),(.034,.16),(0,.56),(-.034,.16)],.024,k,.007);[m.poly([(t*.02,.02),(t*.13,.10),(t*.17,.36),(t*.115,.20),(t*.02,.12)][::t],.020,k,.005) for t in(1,-1)];m.pop();m.pop()
def maid(m,x,y,z,s,a,west): # the two maids of clay, black hats, white faces: one with the seal of the lord, one with his book
    q=(x,y,z,s,a);stat(m,'maid',*q,dict(top='#3f7a56',low='#3f7a56',hem='#efe8d6',shoe='#1a1618') if west else dict(top='#a8362a',low='#a8362a',hem='#efe8d6',shoe='#1a1618'),skin='#f4e8dc')
    if m.lod:return
    headf(m,'maid',*q);futou(m,ears=0);m.pop();m.pop();m.push(x,y,z,a);c=(LIME,'#b03a2c' if west else '#3f7a56');m.lathe([(.205*s,.92*s),(.215*s,.96*s),(.205*s,1.00*s)],c,20,0,0,.06*s);[m.tube([[t*.03*s,.94*s,.27*s],[t*.045*s,.60*s,.30*s],[t*.05*s,.30*s,.31*s]],[.022,.03,.03],c,7) for t in(1,-1)]
    if west:m.box(-.13,1.06*s,.20*s,.13,1.06*s+.15,.20*s+.24,(FINE,'#8a2418'),.01);m.box(-.14,1.06*s+.15,.20*s-.01,.14,1.06*s+.19,.20*s+.25,G_,.01);m.box(-.05,1.06*s+.19,.20*s+.06,.05,1.06*s+.27,.20*s+.17,G_,.02)
    else:m.push(0,1.07*s,.25*s,0,-.5);m.box(-.11,0,-.03,.11,.30,.03,(HANJI,'#efe6cc'),.006);m.push(0,.15,.0315);pict(m,'v:春秋',.11,.29);m.pop();m.pop()
    m.pop()
# ---- brick walls with openings
GB_=(.47,.42,.38)
def brk2(m,x0,x1,y0,y1,z,rg,sg=1):
    if m.lod:m.push(0,0,z,0 if sg>0 else PI);m.quad([x0,y0,0],[x1,y0,0],[x1,y1,0],[x0,y1,0],(LIME,'#7c6e62'),seg=3) if sg>0 else m.quad([-x1,y0,0],[-x0,y0,0],[-x0,y1,0],[-x1,y1,0],(LIME,'#7c6e62'),seg=3);m.pop()
    elif x1-x0>.05 and y1-y0>.05:brk_(m,x0,x1,y0,y1,z,rg,sg)
def bwall(m,x0,x1,y0,y1,rg,holes=(),zo=.26,zi=-.20,inner='#e8dfc8',door=False): # outer face at +zo, brick; inner face plaster at zi. holes: (middle, width, foot, height with the arch, leaves). The wall runs along x
    z0=zi;H=sorted(holes);x=x0;P=[];m.box(x0+.2,y1-.02,-.035,x1-.2,y1+.62,.035,(LIME,'#c9c0a4'),0,1) # plaster between the beam and the purlin
    for c,w,f,h,lv in H:
        P.append((x,c-w/2,y0,y1));P.append((c-w/2,c+w/2,f+h,y1));x=c+w/2
        if f>y0+.02:P.append((c-w/2,c+w/2,y0,f))
    P.append((x,x1,y0,y1))
    for a,b,c,d in P:
        if b-a<.02:continue
        m.box(a,c,zi,b,d,zo-.022,(LIME,'#8a7a6e'),0,1.2,skip='');brk2(m,a,b,c,d,zo-.022,rg)
        if inner:m.quad([b,c,zi-.004],[a,c,zi-.004],[a,d,zi-.004],[b,d,zi-.004],(LIME,inner),seg=.9)
    k=(GRAN,GR);V=(FINE,'#6e6258')
    for c,w,f,h,lv in H:
        r=w/2;y=f+h-r;n=11 if not m.lod else 6;t=np.linspace(0,PI,n)
        for s in(1,-1):
            q=[(c+s*r,y),(c+s*r,f+h)]+[(c+s*r*math.cos(u),y+r*math.sin(u)) for u in np.linspace(PI/2,0,n//2+1)[:-1]];q=q if s<0 else q[::-1];A=0.
            A=sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(len(q)));q=q if A>0 else q[::-1];m.push(0,0,(zo+zi)/2);m.poly(q,zo-zi,V,0);m.pop()
        for u,v in zip(t[:-1],t[1:]):
            a=(u+v)/2;m.push(c+math.cos(a)*(r+.09),y+math.sin(a)*(r+.09),zo+.0,0,0,a-PI/2);l=(r+.18)*(v-u)/2;m.box(-l,-.09,-.10,l,.09,.022,V,.006,.4);m.pop()
        if f>y0+.02:m.box(c-r-.10,f-.10,zi-.02,c+r+.10,f,zo+.05,k,.012,.6,ax=0)
        if lv=='grid':
            m.box(c-r,f,-.02,c+r,f+h,.0,(FINE,'#2a1c16'),0,1) if m.lod else [m.box(c-r+(i+.5)*w/7-.016,f,-.016,c-r+(i+.5)*w/7+.016,f+h,.016,(PAINT,GRN),.004,.8) for i in range(7)]
            if not m.lod:[m.box(c-r,f+(j+.5)*h/8-.014,-.012,c+r,f+(j+.5)*h/8+.014,.012,(PAINT,GRN),.004,.8,ax=0) for j in range(8)]
            m.solid(c-r,zi,c+r,zo,f-3,f+h)
        elif lv in('open','shut'):
            for s in(1,-1):
                m.push(c+s*r*.98,f+.02,zi+.05,(0 if s<0 else PI)+(s*-1.45*(-1) if lv=='open' and s<0 else (1.45*-1 if lv=='open' else 0)));m.box(0,0,-.03,r*.97,h-r*.35,.03,(PAINT,'#8a3222'),.006,.6)
                if not m.lod:[m.box(.03,q,-.045,r*.92,q+.09,.045,(PAINT,'#6e2418'),.005,.6,ax=0) for q in(.2,h*.45,h-r*.35-.2)];
                m.pop()
            if lv=='shut':m.solid(c-r,zi,c+r,zo,f-3,f+h)
    x=x0
    for c,w,f,h,lv in H:m.solid(x,zi,c-w/2,zo,y0-1,y1);x=c+w/2
    m.solid(x,zi,x1,zo,y0-1,y1)
def around(m,Z,X): # frames of the back and side walls: (yaw, length from, to, distance)
    return (PI,X),(PI/2,Z),(-PI/2,Z)
# ---- two roofs one behind the other, meeting in a gutter
def part(m,f,zc,keep): # build f shifted by zc and drop everything beyond the gutter (keep: function of z)
    k=len(m.p);j=len(m.inst);m.push(0,0,zc);R=f();m.pop();A,o=m.st[-1];Ai=np.linalg.inv(A)
    for i in range(k,len(m.p)):
        t=m.t[i]-sum(len(q) for q in m.p[:i]);z=((m.p[i]-o)@Ai.T)[:,2];m.t[i]=m.t[i][keep(z[t].mean(1))]
    N=[]
    for q in m.inst[j:]:
        z=((q[3]-o)@Ai.T)[:,2];g=keep(z)
        if g.any():N.append((q[0],q[1],q[2][g],q[3][g],q[4][g]))
    m.inst[j:]=N;return R
def linkr(m,yax,zc,d): # short roof across the gutter, from ridge to ridge, so that the three ridges form the sign \u5de5
    k=len(m.p);j=len(m.inst);m.push(0,0,zc,PI/2);gable(m,d+.3,d,yax,1.75,0,(0,0),slope=.66);m.pop();A,o=m.st[-1];Ai=np.linalg.inv(A);ok=lambda P:np.abs(((P-o)@Ai.T)[:,0])+np.abs(((P-o)@Ai.T)[:,2]-zc)<d/2-.06;off=sum(len(q) for q in m.p[:k])
    for i in range(k,len(m.p)):t=m.t[i]-off;off+=len(m.p[i]);m.t[i]=m.t[i][ok(m.p[i][t].mean(1))]
    N=[]
    for q in m.inst[j:]:
        g=ok(q[3])
        if g.any():N.append((q[0],q[1],q[2][g],q[3][g],q[4][g]))
    m.inst[j:]=N
def tworoofs(Zb,Zm,Zf,back,front,e=.9,link=False): # Zb back line, Zm line of the gutter, Zf front line. back and front: functions (m,w,d,yax)
    def f(m,w,d,out,yax,**k):
        db=Zm-Zb;df=Zf-Zm;Rb=part(m,lambda:back(m,w,db,yax),(Zb+Zm)/2,lambda z:z<Zm+.02);Rf=part(m,lambda:front(m,w,df,yax),(Zm+Zf)/2,lambda z:z>Zm-.02);L=w/2+e;y=yax+.44;linkr(m,yax,Zm,df) if link else None
        m.box(-L,y-.10,Zm-.22,L,y+.10,Zm+.22,(CLAY,'#7a7a78'),.03 if not m.lod else 0,.6,ax=0);return Rb
    return f
def roofed(f,g): # run pav with another roof over it
    o=Hu.roof;Hu.roof=f
    try:return g()
    finally:Hu.roof=o
def tinted(m,k0,j0): # blue glaze over the tiles laid since then
    c0=np.array([.050,.150,.230])
    for i in range(j0,len(m.inst)):
        n,a,M,o,cc=m.inst[i];c=a[3]
        if (c[:,3]==CLAY).all() and n in('cover','under'):c=c.copy();c[:,:3]=c[:,:3]*c0;c[:,3]=GLAZE;m.inst[i]=(n+'_b',(a[0],a[1],a[2],c,a[4]),M,o,cc)
    if m.lod:
        for c in m.c[k0:]:q=c[:,3]==CLAY;c[q,:3]=c[q,:3]*c0;c[q,3]=GLAZE
def cband(m,x,z,y,r): # white and blue bands round the foot of a column
    if not m.lod:[m.lathe([(r+.004,a),(r+.007,a+.005),(r+.007,b-.005),(r+.004,b)],(PAINT,c),14,x,y,z) for a,b,c in((.0,.36,'#d8d4c4'),(.36,.52,'#34587e'),(.52,.58,'#d8d4c4'))]
def jury(m,x,z,y,h,key,a=0): # board with a line of verse on the face of a column
    m.push(x,y,z,a);m.box(-.17,0,-.02,.17,h,.02,(PAINT,'#6e1c14'),.01,.6);m.push(0,h/2,.0215);pict(m,key,.32,h*.97);m.pop();m.pop()
def posy(m,x,y,z): # paper lotus flowers in a vase
    if m.lod:return
    for i,(a,h,c) in enumerate(((.3,.34,'#c4707a'),(2.4,.26,'#d8a8a4'),(4.4,.20,'#c4707a'))):
        X=x+math.sin(a)*.075;Z=z+math.cos(a)*.075;m.tube([[x,y-.05,z],[(x+X)/2,y+h*.5,(z+Z)/2],[X,y+h,Z]],.006,(CLOTH,'#4a6a3a'),5)
        for ring,(q,r_,t) in enumerate(((7,.030,.35),(6,.018,.12))):
            for k in range(q):b=k*2*PI/q+ring*.4;m.push(X+math.sin(b)*r_*.6,y+h,Z+math.cos(b)*r_*.6,b,0);m.push(0,0,0,0,t+.15);m.poly([(-.012,0),(.012,0),(.021,.035),(0,.075),(-.021,.035)],.003,(CLOTH,c),0);m.pop();m.pop()
        m.push(x+math.sin(a+1)*.07,y+h*.42,z+math.cos(a+1)*.07,0,-PI/2+.3);m.poly([(math.cos(j)*.055,math.sin(j)*.055) for j in np.linspace(0,2*PI,11)[:-1]],.003,(CLOTH,'#5a7a48'),0);m.pop()
def altar_(m,z,y,w=2.4): # high table with the tablet, before it a lower one with the vessels
    table(m,0,z,y,w,.62,1.02,LACR_);m.box(-.20,y+1.02,z-.10,.20,y+1.10,z+.10,(FINE,LACB_),.012);m.push(0,y+1.33,z);m.box(-.09,-.24,-.03,.09,.24,.03,(FINE,'#8a2418'),.02);m.push(0,0,.0315);pict(m,'v:王位',.10,.43);m.pop();m.pop()
    table(m,0,z+.95,y,w*.86,.60,.80,LACB_);m.push(0,y+.80,z+.95);cens(m,.36);m.pop()
    for s in(1,-1):Na.candle(m,s*w*.30,z+.95,y+.80,.42);m.lathe([(0,0),(.05,0),(.06,.02),(.035,.05),(.075,.14),(.06,.22),(.028,.28),(.045,.33)],G_,14,s*w*.38,y+.80,z+.90);posy(m,s*w*.38,y+1.12,z+.90)
def awning(m,x,z,y0,y1,w,d): # canopy cabinet of carved wood over the seat
    R=(FINE,'#7a2018')
    for s in(1,-1):
        for t in(1,-1):m.tube([[x+s*w/2,y0,z+t*d/2],[x+s*w/2,y1,z+t*d/2]],.075,R,12,seg=1.);m.lathe([(.12,0),(.13,.06),(.09,.12)],G_,12,x+s*w/2,y0,z+t*d/2)
    m.box(x-w/2-.10,y1-.02,z-d/2-.10,x+w/2+.10,y1+.12,z+d/2+.10,R,.015,.7);m.box(x-w/2-.22,y1+.12,z-d/2-.22,x+w/2+.22,y1+.22,z+d/2+.22,G_,.015,.7);m.quad([x-w/2,y1-.025,z-d/2],[x+w/2,y1-.025,z-d/2],[x+w/2,y1-.025,z+d/2],[x-w/2,y1-.025,z+d/2],(PAINT,'#2a6a58'),seg=.7);art(m,[x-.8,y1-.03,z-.8],[x+.8,y1-.03,z-.8],[x+.8,y1-.03,z+.8],[x-.8,y1-.03,z+.8],'phx',seg=.8)
    m.push(x,0,z+d/2+.02);strip(m,-w/2,w/2,y1-.34,y1-.03,.04,'gild',1.0);n=int(w/.42)
    for i in range(n):c=-w/2+(i+.5)*w/n;r=w/n/2;m.poly([(c+r,y1-.34),(c-r,y1-.34),(c-r,y1-.47),(c-r*.5,y1-.42),(c,y1-.60),(c+r*.5,y1-.42),(c+r,y1-.47)],.03,G_ if i%2 else R,.004)
    m.pop()
# ---- Dongmyo
DX=np.array([-7.4,-5.7,-2.3,2.3,5.7,7.4]);DZ=np.array([-8.05,-6.45,-3.55,-.65,2.25,5.15,8.05]);DT=.62;DB=1.02;DH=4.35
def dgh(lod): # the hall
    zm=DZ[4];rg0=np.random.default_rng(3)
    back=lambda m,w,d,y:Hu.roof(m,w,d,0,y,ov=1.75,hr=3.0,lift=.50,figs=4,slope=.66,big=1.0);bk0=Hu.roof;back=lambda m,w,d,y:bk0(m,w,d,0,y,ov=1.75,hr=3.0,lift=.50,figs=4,slope=.66,big=1.0)
    front=lambda m,w,d,y:gable(m,w,d,y,1.75,1.15,slope=.66)
    def g(m,X,Z,b):
        rg=m.rg;y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[5]-.1,Z[6]-.12,b+.004)
        # brick on three sides, with small arched windows and one plank door at the back
        for a,L in((PI,X),(PI/2,Z),(-PI/2,Z)):
            m.push(0,0,0,a);e=X[5] if a!=PI else -Z[0];l0,l1=(X[0],X[5]) if a==PI else ((-Z[6]+.2,-Z[0]) if a>0 else (Z[0],Z[6]-.2));c=[(0,1.05,b,2.25,'shut')] if a==PI else [(q*(-1 if a>0 else 1),.62,b+1.75,.95,'grid') for q in(-5.0,-2.1,.8)]
            m.push(0,0,e);bwall(m,l0-.24,l1+.24,DT-.12,b+DH-.44,rg,c,zi=-.25);m.box(l0-.3,b+DH-.46,-.24,l1+.3,b+DH-.37,.30,(CLAY,'#8a8884'),.01,.8,ax=0);m.pop();m.pop()
        # beams from wall to wall over the inner columns
        for z in Z[1:6]:beamx(m,X[0]+.1,X[5]-.1,b+DH-.12,z,.42,.30,'beam')
        for x in X[1:5]:beamz(m,Z[0]+.1,Z[6]-.1,b+DH-.36,x,.34,.26,'beam2')
        for x in X[1:5]:
            for z in Z[1:6]:
                if (x,z) in CL:cband(m,x,z,b+.02,.215)
        # between the front room and the hall: doors of planks and lattice, open in the middle
        for i in range(1,4):
            p=(X[i]+.2,X[i+1]-.2);fill(m,p,(b,b+3.05),'door',rg,z=Z[4],open_=1 if i==2 else 0,nl=4 if i!=2 else 6,tr=0,low=.7);beamx(m,*p,b+3.22,Z[4],.30,.22,'beam2');lattice(m,p[0],b+3.38,p[1],b+DH-.35,Z[4],'sq',(PAINT,CELD),p=.13) if not m.lod else None
        # the lord under his canopy, behind him the five peaks with sun and moon
        m.box(-2.05,b,-6.75,2.05,b+.42,-4.35,(GRAN,GR),.03,.7);m.box(-1.96,b+.42,-6.66,1.96,b+.52,-4.44,RL,.012,.7);m.solid(-2.05,-6.75,2.05,-4.35,b-1,b+.5);awning(m,0,-5.55,b+.52,b+3.95,3.55,2.10)
        m.push(0,b+2.15,-6.52);m.box(-1.70,-1.62,-.05,1.70,1.45,-.004,RL,.01);pict(m,'obong',3.24,2.66);m.pop();guan(m,0,b+.52,-5.55,1.62,True)
        for s in(1,-1):m.box(s*1.98-.42,b,-3.98-.42,s*1.98+.42,b+.22,-3.98+.42,RL,.015);maid(m,s*1.98,b+.22,-3.98,1.18,-s*PI/2,s<0);m.solid(s*1.98-.4,-4.4,s*1.98+.4,-3.56,b-1,b+2)
        altar_(m,-3.35,y);m.solid(-1.2,-3.7,1.2,-2.05,b-1,b+1)
        # the four who followed him, two and two, face to face between the columns
        for f,x,z,s,a in((zhou,-2.55,-1.95,1.40,PI/2),(wang,-2.55,.75,1.36,PI/2),(ping,2.55,-1.95,1.38,-PI/2),(zhao,2.55,.75,1.40,-PI/2)):
            m.box(x-.62,b,z-.85,x+.62,b+.30,z+.85,RL,.02,.7);[strip(m,0,0,0,0,0,'gild',1.) for _ in()];f(m,x,b+.30,z,s,a);m.solid(x-.62,z-.85,x+.62,z+.85,b-1,b+2.4)
        for s in(1,-1):Na.candle(m,s*1.35,-1.2,y,1.45);jury(m,s*2.3,Z[4]-.28,b+.75,2.2,'v:萬古忠心' if s<0 else 'v:千秋義氣',PI) if 0 else jury(m,s*2.3,Z[4]+.26,b+.75,2.2,'v:光并日月' if s>0 else 'v:仰不愧俯不怍')
        for s in(1,-1):jury(m,s*2.3,Z[6]+.25,b+.75,2.2,'v:萬古忠心' if s>0 else 'v:千秋義氣')
        # front room: incense table, a bell and a drum
        table(m,0,3.55,y,1.6,.62,.86,LACR_);m.push(0,y+.86,3.55);cens(m,.34);m.pop();m.box(-1.0,y,4.5,1.0,y+.016,6.4,(MAT,'#c9b478'),.003,.6);J.drum(m,-4.0,3.6,y,.56);J.bells(m,4.0,3.5,y,0,True) if hasattr(J,'bells') and 0 else None
        m.push(0,b+3.42,Z[4]+.16,0,.10);m.box(-1.30,-.36,-.03,1.30,.36,.0,(PAINT,'#5a1a12'),.01);pict_z(m,'s:顯靈昭德王廟',2.44,.61);m.pop()
        m.quad([X[0],b+DH+.10,Z[0]],[X[5],b+DH+.10,Z[0]],[X[5],b+DH+.10,Z[6]],[X[0],b+DH+.10,Z[6]],(PAINT,'#7a2c1e'),seg=1.2)
    CL=[(x,z) for x in DX[1:5] for z in DZ[1:6]]
    def st(s,i):return dict(style='door',kind='sq',low=.55,open_=1 if i in(1,2,3) else 0,tr=.75) if s=='F' else None
    m=roofed(tworoofs(DZ[0],zm,DZ[6],back,front,link=True),lambda:pav(lod,2301,DX,DZ,DT,DB,DH,.21,st,'hip',ov=1.75,out=1.35,sign=None,boards=[],furn=g,cl=CL,steps=(('B',0,1.8),),ceil=not lod))
    if lod:
        rg=m.rg
        for a in(PI,PI/2,-PI/2):m.push(0,0,0,a);e=DX[5] if a!=PI else -DZ[0];l=DX[5] if a==PI else DZ[6];brk2(m,-l-.2,l+.2,DT-.1,DB+DH-.44,e+.26,rg);m.pop()
        for i in range(5):m.quad([DX[i],DB,DZ[5]],[DX[i+1],DB,DZ[5]],[DX[i+1],DB+DH-.4,DZ[5]],[DX[i],DB+DH-.4,DZ[5]],(PAINT,'#5e2418'),seg=3)
    m.push(0,DB+DH-.42,DZ[6]+.36,0,.14);m.box(-1.36,-.36,-.05,1.36,.36,-.004,(PAINT,'#5a1a12'),.01);pict_z(m,'s:顯靈昭德王廟',2.44,.61);m.pop();return m
def pict_z(m,k,w,h):m.push(0,0,.004);pict(m,k,w,h);m.pop()
def wdae(m,W,z0,z1,h,rg,ws=4.2,side=True): # terrace before a hall: three courses, a stair in the middle with two dragon heads, side stairs
    tier(m,-W,W,z0,z1,h,0,rg,cap=.24,skip='b');slabs(m,-W+.40,z0,W-.40,z1-.40,h,rg,1.0) if m.lod else paving(m,-W+.42,z0,W-.42,z1-.42,h,.40,BR);m.quad([-W+.3,h-.014,z1-.3],[W-.3,h-.014,z1-.3],[W-.3,h-.014,z0],[-W+.3,h-.014,z0],(EARTH2,'#6c665a'),seg=4)
    m.push(0,0,z1);stairs(m,ws,h,0,rg,n=5,run=.36);[dstone(m,s*(ws/2+.13),h*.42,1.62) for s in(1,-1)];m.pop()
    if side:[(m.push(s*(W-5.55),0,z1),stairs(m,1.5,h,0,rg,n=5,run=.34),m.pop()) for s in(1,-1)]
def dstone(m,x,y,z): # stone head of a beast at the foot of a cheek stone
    if m.lod:m.box(x-.16,0,z-.1,x+.16,y+.3,z+.4,(GRAN,GR),0,1);return
    k=(GRAN,'#cfc6b8');m.box(x-.20,-.3,z-.25,x+.20,.16,z+.40,k,.03,.4);m.tube([[x,.10,z-.10],[x,.32,z-.05],[x,.46,z+.10]],[.19,.18,.17],k,11);m.lathe([(0,-.20),(.17,-.13),(.20,.02),(.15,.16),(0,.20)],k,13,x,.50,z+.12);m.box(x-.13,.36,z+.18,x+.13,.52,z+.42,k,.05,.12);m.box(x-.10,.30,z+.16,x+.10,.36,z+.36,k,.03,.12)
    for s in(1,-1):m.lathe([(0,-.045),(.045,0),(0,.045)],(GRAN,'#b4aa9c'),8,x+s*.12,.58,z+.26);m.tube([[x+s*.10,.64,z+.04],[x+s*.16,.74,z-.08],[x+s*.14,.78,z-.20]],[.05,.04,.015],k,6);[m.tube([[x+s*.17,.50-.09*i,z+.02],[x+s*.25,.46-.09*i,z-.08],[x+s*.22,.42-.09*i,z-.18]],[.05,.045,.02],k,6) for i in range(3)]
def dwt(lod):m=Mesh(2302,lod);wdae(m,9.6,-4.6,4.6,.98,m.rg);return m
def hdg(lod,L=3.6): # clipped screen of juniper, taller than a man, at a corner of the terrace: two legs
    m=Mesh(2303,lod);Hw.hedge(m,-L/2,L/2,0,2.1);m.push(L/2-.30,0,-L/2+.55,PI/2);Hw.hedge(m,-L*.36,L*.36,0,2.1);m.pop()
    if lod: # far away: the same body, uneven and mottled as leaves are
        m=Mesh(2303,1)
        for q,l in((0,L/2),(1,L*.36)):
            if q:m.push(L/2-.30,0,-L/2+.55,PI/2)
            m.box(-l,-.2,-.30,l,2.12,.30,(CLOTH,'#47683a'),0,.24);m.solid(-l,-.3,l,.3,-.5,2.1)
            if q:m.pop()
        for p,c in zip(m.p,m.c):
            k=np.sin(np.round(p,2)@np.array([[12.9,78.2,37.7],[39.3,11.1,83.1],[73.1,52.2,9.7],[26.6,64.3,17.9]]).T)*43758.5;k=k-np.floor(k);p+=(k[:,:3]-.5)*.13;c[:,:3]*=.16+.62*k[:,3:]**1.6
    for c in m.c:c[c[:,3]==CLOTH,:3]*=np.array([.72,.82,.95])
    return m
def mural(m,k,x,y,z,w=2.1): # painting on the plaster, framed in green
    h=w*176/250;m.push(x,y,z);m.box(-w/2-.07,-h/2-.07,-.02,w/2+.07,h/2+.07,-.001,(PAINT,'#2a6a58'),.004,.7);pict(m,k,w,h);m.pop()
def stele_(m,x,z,y,h=2.1): # stone with the text of two kings, on a plinth, under a roof-shaped cap
    m.box(x-.72,y,z-.42,x+.72,y+.46,z+.42,(GRAN,GR),.03,.5);m.box(x-.45,y+.46,z-.13,x+.45,y+.46+h*.78,z+.13,(GRAN,'#66625e'),.012,.6);m.push(x,y+.46+h*.39,z+.1315);pict(m,'v:stele',.86,h*.74);m.pop();m.box(x-.62,y+.46+h*.78,z-.30,x+.62,y+.52+h*.86,z+.30,(GRAN,GR),.05,.4);m.box(x-.42,y+.50+h*.86,z-.15,x+.42,y+.60+h*.92,z+.15,(GRAN,GR),.05,.4);m.solid(x-.72,z-.42,x+.72,z+.42,y-1,y+h)
def stl(lod):m=Mesh(2330,lod);stele_(m,0,0,-.05,2.3);return m
def dsh(lod): # side hall: three bays with paintings of the deeds of Guan Yu, a closed room and a stele room at the ends
    X=np.array([-6.9,-4.2,-1.4,1.4,4.2,6.9]);Z=np.array([-2.9,-1.35,1.35,2.9]);b=.62;H=2.95
    def g(m,X,Z,b):
        rg=m.rg;y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[5]-.1,Z[3]-.1,b+.004)
        for a,l,e in((PI,X[5],-Z[0]),(PI/2,Z[3],X[5]),(-PI/2,Z[3],X[5])):m.push(0,0,e if 0 else 0,a);m.push(0,0,e);bwall(m,-l-.215,l+.215,.30,b+H-.40,rg,zo=.25,zi=-.16);m.pop();m.pop()
        for x in(X[1],X[4]):m.box(x-.07,b,Z[0]+.1,x+.07,b+H-.3,Z[3]-.16,(LIME,'#e8dfc8'),.004,.8);m.solid(x-.1,Z[0],x+.1,Z[3],b-1,b+3)
        for i in range(3):mural(m,'gw%d'%i,(X[i+1]+X[i+2])/2,b+1.62,Z[0]+.185,2.3);table(m,(X[i+1]+X[i+2])/2,Z[0]+1.0,y,1.3,.5,.72,LACB_)
        m.push(0,y+.72,Z[0]+1.0);cens(m,.26);m.pop();stele_(m,(X[4]+X[5])/2,-.7,b)
        J.cab(m,(X[0]+X[1])/2,Z[0]+.65,y,1.6,1.7,.6,LACR);Hs.lampstand(m,X[0]+.6,.5,y)
    st=lambda s,i:(dict(style='door',kind='sq',low=.6,open_=1) if i in(1,2,3) else dict(style='bars',low=.9) if i==4 else PL) if s=='F' else None
    m=pav(lod,2304,X,Z,.38,b,H,.16,st,'gab',.95,1.1,boards=[],furn=g,cl=[(x,z) for x in X[1:5] for z in Z[1:3] if abs(x)<4],steps=(('F',0,4.6),('F',(X[4]+X[5])/2,1.5)),ceil=False)
    if lod:[(m.push(0,0,0,a),brk2(m,-l-.2,l+.2,.3,b+H-.4,e+.24,m.rg),m.pop()) for a,l,e in((PI,6.9,2.9),(PI/2,2.9,6.9),(-PI/2,2.9,6.9))];m.quad([X[0],b,Z[0]+.2],[X[5],b,Z[0]+.2],[X[5],b+H,Z[0]+.2],[X[0],b+H,Z[0]+.2],(LIME,'#b8a888'),seg=3)
    for s in(1,-1):gfill(m,s*(6.9),Z,b+H,s)
    return m
def gfill(m,x,Z,y,s,ov=1.1): # brick under the gable
    d=Z[-1]-Z[0];B=d/2+ov*.85;n=16 if not m.lod else 6;h=d/2*.62*.92;m.push(0,0,0,s*PI/2)
    for i in range(n):q=d/2*(1-(i+.2)/n);brk2(m,-q,q,y-.42+(h+.75)*i/n,y-.42+(h+.75)*(i+1)/n,abs(x)+.24,m.rg)
    m.pop()
def big_gate(lod):return J.gt(lod,2305,9.8,4.4,.46,3.35,(0,1,2),1.18,r=.20,ws=8.6)
def nig(lod): # inner gate: three bays, brick at both ends up into the gable, leaves only in the line of the middle columns
    m=J.gt(lod,2306,9.2,4.8,.50,3.25,(0,1,2),1.16,r=.19,ws=8.2);w,d,b,yc=9.2,4.8,.50,3.75
    for a in(PI/2,-PI/2):
        m.push(0,0,0,a);bwall_out(m,-d/2-.2,d/2+.2,.3,yc-.1,w/2+.26,m.rg);n=6 if lod else 12
        for i in range(n):q=(d/2+.2)*(1-(i+.35)/n);brk2(m,-q,q,yc-.1+1.75*i/n,yc-.1+1.75*(i+1)/n,w/2+.26,m.rg)
        m.pop()
    if not lod: # curtains drawn aside between the front columns
        X=bay(3,9.2,1.16)
        for i in range(3):
            for s in(1,-1):
                n=14;u=np.linspace(0,1,n);x0=X[i]+.24 if s>0 else X[i+1]-.24;P=np.array([[(x0+s*.55*v*(.35+.65*abs(2*h-.7)**1.3 if h<.9 else 1),b+.25+(yc-b-.75)*h,d/2-.10+.03*math.sin(v*30)) for h in(0,.2,.35,.55,.8,1)] for v in u]);U=np.array([[(v*.9,h*2) for h in(0,.2,.35,.55,.8,1)] for v in u]);m.grid(P,U,(CLOTH,'#a83a2c' if i==1 else '#3a5a7a'),flip=s<0);m.grid(P-[0,0,.005],U,(CLOTH,'#a83a2c' if i==1 else '#3a5a7a'),flip=s>0)
            m.box(X[i]+.2,yc-.62,d/2-.16,X[i+1]-.2,yc-.42,d/2-.04,(CLOTH,'#c8a24e'),.02,.4)
    return m
def bwall_out(m,x0,x1,y0,y1,z,rg):m.box(x0,y0,z-.30,x1,y1,z-.022,(LIME,'#8a7a6e'),0,1.2);brk2(m,x0,x1,y0,y1,z-.022,rg);m.solid(x0,z-.3,x1,z,y0-1,y1)
def sid(lod): # one-bay room of a gatekeeper, walls of brick against fire
    def g(m,X,Z,b):k=b+.013;sdesk(m,0,-.5,k);mats(m,[(0,.25)],k);Hs.quilt(m,X[1]-.7,k,Z[0]+.4,0,['#7a8aa0','#c8b890'],w=.7)
    m=pav(lod,2307,[-1.5,1.5],[-1.75,1.75],.30,.50,2.45,.14,lambda s,i:DO if s=='F' else V_ if s=='B' else None,'gab',.5,.9,boards=[],furn=g,steps=(('F',0,1.4),),ceil=False,rooms=((-1.5,1.5,-1.75,1.75),))
    for s in(1,-1):m.push(0,0,0,s*PI/2);bwall_out(m,-1.95,1.95,.2,2.6,1.72,m.rg);m.pop()
    return m
def eom(lod): # platform for the king's tent: three courses, on it two more; the middle stair with cloud cheeks and beasts, side stairs of three steps
    m=Mesh(2308,lod);rg=m.rg;W,D=6.3,4.6;h=.93;tier(m,-W,W,-D,D,h,0,rg,cap=.24);m.quad([-W+.4,h-.01,D-.4],[W-.4,h-.01,D-.4],[W-.4,h-.01,-D+.4],[-W+.4,h-.01,-D+.4],(EARTH2,'#a3957c'),seg=.8);w,d,h2=3.9,2.7,.55;m.push(0,0,-1.0);tier(m,-w,w,-d,d,h2,h,rg,cap=.22);m.quad([-w+.4,h+h2-.01,d-.4],[w-.4,h+h2-.01,d-.4],[w-.4,h+h2-.01,-d+.4],[-w+.4,h+h2-.01,-d+.4],(EARTH2,'#a8987c'),seg=.8);m.push(0,0,d);stairs(m,1.6,h2,h,rg,n=3,run=.34);m.pop();m.pop()
    m.push(0,0,D);stairs(m,2.6,h,0,rg,n=5,run=.36);[dstone(m,s*1.43,.4,1.62) for s in(1,-1)];m.pop();[(m.push(s*4.3,0,D),stairs(m,1.3,h,0,rg,n=4,run=.34,cheek=False),m.pop()) for s in(1,-1)]
    if not lod:[m.lathe([(.05,0),(.085,.02),(.085,.06),(.05,.08)],(BRONZE,'#4a4038'),12,x*w*.86,h+h2-.01,-1+z*d*.80) for x in(1,-1) for z in(1,-1)]
    return m
# ---- Nammyo. The hall looks east
NX=np.array([-5.45,-2.15,2.15,5.45]);NZ=np.array([-6.2,-4.0,-1.6,.8,3.0,6.2]);NT=.66;NB_=1.04;NH=4.0
def nhl(lod):
    zm=NZ[4]
    def back(m,w,d,y):k,j=len(m.c),len(m.inst);r=gable(m,w,d,y,1.45,1.0,slope=.68);tinted(m,k,j);return r
    front=lambda m,w,d,y:gable(m,w,d,y,1.45,1.0,slope=.60)
    def g(m,X,Z,b):
        rg=m.rg;y=b+.012;ftile(m,X[0]+.1,Z[4]+.1,X[3]-.1,Z[5]-.1,b+.004);umaru(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[4]-.1,b+.005)
        for a in(PI,PI/2,-PI/2):
            m.push(0,0,0,a);e=X[3] if a!=PI else -Z[0];l0,l1=(X[0],X[3]) if a==PI else ((-Z[5]+.2,-Z[0]) if a>0 else (Z[0],Z[5]-.2));c=[] if a==PI else [(Z[4]*(-1 if a>0 else 1)+(-1.55 if a>0 else 1.55),1.10,b,2.2,'open')]
            m.push(0,0,e);bwall(m,l0-.24,l1+.24,NT-.12,b+NH-.42,rg,c,zi=-.24);m.box(l0-.3,b+NH-.46,-.24,l1+.3,b+NH-.37,.30,(CLAY,'#8a8884'),.01,.8,ax=0);m.pop();m.pop()
        for z in Z[1:5]:beamx(m,X[0]+.1,X[3]-.1,b+NH-.12,z,.40,.28,'beam')
        for x in X[1:3]:beamz(m,Z[0]+.1,Z[5]-.1,b+NH-.34,x,.34,.26,'beam2')
        for i in range(3):p=(X[i]+.2,X[i+1]-.2);fill(m,p,(b,b+2.95),'door',rg,z=Z[4],open_=1 if i==1 else 0,nl=4,tr=.62,low=.7);beamx(m,*p,b+3.12,Z[4],.30,.22,'beam2')
        ceilb(m,X[0],Z[0],X[3],Z[4],b+NH+.10)
        m.box(-1.75,b,-5.85,1.75,b+.50,-3.55,RL,.02,.7);m.push(0,b+.08,-3.548);strip(m,-1.7,1.7,0,.36,0,'gild',1.0);m.pop();m.solid(-1.75,-5.85,1.75,-3.55,b-1,b+.5);awning(m,0,-4.70,b+.50,b+3.45,3.20,2.05);guan(m,0,b+.50,-4.85,1.42,False)
        for s in(1,-1): # curtains of patterned silk gathered at the posts
            u=np.linspace(0,1,18);h_=(0,.2,.36,.6,.85,1);P=np.array([[(s*(1.56-.75*v*(.22+.78*max(0,(h-.3)/.7)**.8 if h>.3 else .22+.25*(.3-h)/.3)),b+.62+2.55*h,-3.66+.035*math.sin(v*36)) for h in h_] for v in u]);U=np.array([[(v*1.1,h*2.4) for h in h_] for v in u]);m.grid(P,U,(CLOTH,'#b0802c'),flip=s>0);m.grid(P-[0,0,.006],U,(CLOTH,'#8a2a30'),flip=s<0)
        m.box(-.30,b+.50,-3.98,.30,b+.72,-3.62,RL,.012);stat(m,'guan',0,b+.72,-3.92,.36,0,gold=True);altar_(m,-2.75,y,2.2);m.solid(-1.1,-3.1,1.1,-1.4,b-1,b+1)
        for f,x,z,s,a in((zhou,-3.35,-2.9,1.22,PI/2),(ping,-3.35,-.5,1.20,PI/2),(wang,3.35,-2.9,1.20,-PI/2),(zhao,3.35,-.5,1.22,-PI/2)):m.box(x-.58,b,z-.75,x+.58,b+.28,z+.75,RL,.02,.7);f(m,x,b+.28,z,s,a);m.solid(x-.58,z-.75,x+.58,z+.75,b-1,b+2.2)
        for s in(1,-1): # banners, fans and canopies on stands along the side walls
            for i,k in enumerate(('gae','seon','jeong','seon')):stand_(m,s*5.0,-5.1+i*1.55,y,k,i)
            Na.candle(m,s*1.25,-1.0,y,1.35);jury(m,s*2.15,Z[4]+.25,b+.72,2.1,'v:萬古忠心' if s>0 else 'v:千秋義氣')
        table(m,0,3.75,y,1.4,.58,.84,LACR_);m.push(0,y+.84,3.75);cens(m,.32);m.pop();m.box(-1.7,y,4.3,1.7,y+.016,5.9,(MAT,'#c9b478'),.003,.6)
        m.push(0,b+3.38,Z[4]+.16,0,.10);m.box(-1.22,-.34,-.03,1.22,.34,0,(PAINT,'#5a1a12'),.01);pict_z(m,'s:顯靈昭德王廟',2.3,.575);m.pop()
    m=roofed(None,lambda:0) if 0 else None
    o=Hu.gable
    Hu.gable=lambda m,w,d,yax,*a,**k:tworoofs(NZ[0],zm,NZ[5],back,front)(m,w,d,0,yax)
    try:m=pav(lod,2309,NX,NZ,NT,NB_,NH,.20,lambda s,i:None,'gab',ov=1.45,out=1.2,boards=[],furn=g,cl=[(x,z) for x in NX[1:3] for z in NZ[1:5]]+[(x,NZ[4]) for x in(NX[0]+.4,NX[3]-.4)]*0,steps=(('F',0,3.6),('F',-4.2,1.5),('F',4.2,1.5)),ceil=False)
    finally:Hu.gable=o
    if lod:
        for a in(PI,PI/2,-PI/2):m.push(0,0,0,a);e=NX[3] if a!=PI else 6.2;l=NX[3] if a==PI else 6.2;brk2(m,-l-.2,l+.2,NT-.1,NB_+NH-.42,e+.26,m.rg);m.pop()
        for i in range(3):m.quad([NX[i],NB_,NZ[4]],[NX[i+1],NB_,NZ[4]],[NX[i+1],NB_+NH-.4,NZ[4]],[NX[i],NB_+NH-.4,NZ[4]],(PAINT,'#5e2418'),seg=3)
    for s in(1,-1): # brick goes on up under both gables
        m.push(0,0,0,s*PI/2)
        for z0,z1,h in((NZ[0],NZ[4],3.05),(NZ[4],NZ[5],1.15)):
            c=(z0+z1)/2*(-s);q0=(z1-z0)/2;n=(8 if h>2 else 4)*(1 if m.lod else 2)
            for i in range(n):q=q0*(1-(i+.35)/n);brk2(m,c-q,c+q,NB_+NH-.38+(h+.6)*i/n,NB_+NH-.38+(h+.6)*(i+1)/n,NX[3]+.26,m.rg)
        m.pop()
    return m
def ceilb(m,x0,z0,x1,z1,y):coffers(m,x0+.12,z0+.12,x1-.12,z1-.12,y,.52) if not m.lod else None
def stand_(m,x,z,y,k,i): # state emblem on a red pole in a wooden foot
    m.box(x-.16,y,z-.16,x+.16,y+.16,z+.16,RL,.015);m.tube([[x,y+.1,z],[x,y+2.5,z]],.022,RL,9);T=y+2.5
    if k=='gae':m.lathe([(.05,T+.10),(.40,T-.05),(.43,T-.10),(.42,T-.62),(.40,T-.62),(.40,T-.10),(.03,T+.05)],(CLOTH,'#a83226' if i%2==0 else '#c8a24e'),18,x,0,z);m.lathe([(0,T+.24),(.05,T+.18),(.05,T+.12),(.03,T+.09)],G_,10,x,0,z)
    elif k=='seon':m.push(x,T-.16,z,PI/2);a=np.linspace(-.35,PI+.35,15);m.poly([(math.cos(t)*.36,math.sin(t)*.42) for t in a],.03,(CLOTH,'#2f5f7a' if i==1 else '#a83226'),.006);m.poly([(math.cos(t)*.24,.03+math.sin(t)*.29) for t in a],.042,(CLOTH,'#d8b050'),.006);m.pop()
    else:m.tube([[x,T-.05,z-.30],[x,T-.05,z+.30]],.016,G_,7);[m.box(x-.012,T-1.55,z-.20+.0*q,x+.012,T-.06,z+.20,(CLOTH,'#c8982c'),.004,.3) for q in(0,)];m.lathe([(0,T+.16),(.045,T+.08),(.02,T)],G_,9,x,0,z)
def nsd(lod,seed,far): # painted hall of six bays: five with pictures, the room at the far end closed. far: +1 when that is at +x
    X=np.linspace(-6.9,6.9,7);Z=np.array([-2.1,2.1]);b=.60;H=2.75;q=lambda i:i==(5 if far>0 else 0)
    def g(m,X,Z,b):
        rg=m.rg;y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[6]-.1,Z[1]-.1,b+.004);xr=X[5] if far>0 else X[1]
        m.push(0,0,0,PI);m.push(0,0,2.1);bwall(m,-7.115,7.115,.28,b+H-.40,rg,zo=.25,zi=-.16);m.pop();m.pop();m.push(0,0,0,far*PI/2);m.push(0,0,6.9);bwall(m,-2.315,2.315,.28,b+H-.40,rg,zo=.25,zi=-.16);m.pop();m.pop()
        m.box(xr-.07,b,Z[0]+.1,xr+.07,b+H-.3,Z[1]-.1,(LIME,'#e8dfc8'),.004,.8);m.solid(xr-.1,Z[0],xr+.1,Z[1],b-1,b+3);i0=0 if far>0 else 1
        for i in range(5):mural(m,'gw%d'%i,(X[i0+i]+X[i0+i+1])/2,b+1.55,Z[0]+.185,1.9)
        [table(m,(X[i0+i]+X[i0+i+1])/2,Z[0]+.85,y,1.1,.44,.70,LACB_) for i in(1,3)];m.push((X[i0+2]+X[i0+3])/2,y,Z[0]+1.0);cens(m,.5);m.pop();J.cab(m,(X[5]+X[6])/2*far,Z[0]+.6,y,1.3,1.5,.55,LACR)
    m=pav(lod,seed,X,Z,.34,b,H,.15,lambda s,i:(PL if q(i) else dict(style='door',kind='sq',low=.6,open_=1)) if s=='F' else None,'gab',.8,.65,boards=[],furn=g,steps=(('F',-far*1.1,4.2),),ceil=False)
    if lod:brk2(m,-7.1,7.1,.3,b+H-.4,-2.34,m.rg,-1);m.quad([-6.9,b,-1.9],[6.9,b,-1.9],[6.9,b+H,-1.9],[-6.9,b+H,-1.9],(LIME,'#b8a888'),seg=3)
    gfill(m,far*6.9,Z,b+H,far,.65);return m
def nst(lod): # stele house: two bays with a roof higher than that of the hall beside it, the two stones of 1785 behind bars
    X=np.array([-2.5,0,2.5]);Z=np.array([-2.3,2.3])
    def g(m,X,Z,b):
        rg=m.rg;ftile(m,X[0]+.1,Z[0]+.1,X[2]-.1,Z[1]-.1,b+.004)
        for a,e,l in((PI,2.3,2.5),(PI/2,2.5,2.3),(-PI/2,2.5,2.3)):m.push(0,0,0,a);m.push(0,0,e);bwall(m,-l-.215,l+.215,.28,b+3.15,rg,zo=.25,zi=-.16);m.pop();m.pop()
        stele_(m,-1.25,-.5,b,2.3);stele_(m,1.25,-.5,b,2.3)
    m=pav(lod,2312,X,Z,.42,.66,3.55,.17,lambda s,i:dict(style='bars',low=.95) if s=='F' else None,'gab',.75,1.0,boards=[],furn=g,steps=(('F',0,2.2),),ceil=False)
    if lod:[(m.push(0,0,0,a),brk2(m,-l-.2,l+.2,.3,3.8,e+.24,m.rg),m.pop()) for a,e,l in((PI,2.3,2.5),(PI/2,2.5,2.3),(-PI/2,2.5,2.3))]
    [gfill(m,s*2.5,Z,.66+3.55,s,1.0) for s in(1,-1)];return m
def nbp(lod): # small house of brick with one door and a roof that runs to a point
    def g(m,X,Z,b):
        rg=m.rg;ftile(m,-1.6,-1.6,1.6,1.6,b+.004)
        for a in(0,PI/2,PI,-PI/2):m.push(0,0,0,a);m.push(0,0,1.75);l=1.965;bwall(m,-l,l,.24,b+2.44,rg,[(0,1.10,b,1.95,'open')] if a==0 else [],zo=.25,zi=-.16);m.pop();m.pop()
        table(m,0,-1.1,b+.01,1.5,.6,.8,LACR_);J.vessels(m,-.65,.65,-1.36,-.86,b+.81) if not m.lod else None;J.cab(m,-1.2,.3,b+.01,.8,1.3,.5,LACR) if 0 else None
    m=pav(lod,2313,[-1.75,1.75],[-1.75,1.75],.34,.52,2.75,.15,lambda s,i:None,'pyr',.7,1.0,figs=2,big=.6,boards=[],furn=g,steps=(('F',0,1.5),),ceil=False)
    if lod:[(m.push(0,0,0,a),brk2(m,-1.95,1.95,.24,2.75,1.99,m.rg),m.pop()) for a in(0,PI/2,PI,-PI/2)]
    return m
def flp(lod,k,c): # tall pole between two stones, the long banner with four characters
    m=Mesh(2314,lod);[m.box(s*.22-.09,-.5,-.16,s*.22+.09,1.15,.16,(GRAN,GR),.03,.5) for s in(1,-1)];m.tube([[0,-.4,0],[0,5,0],[.02,10.2,0]],[.10,.085,.05],(PAINT,'#8a2c20'),12,seg=1.5);m.box(-.35,.55,-.03,.35,.68,.03,(BEAM,'#5a4028'),.01);m.lathe([(0,.42),(.05,.34),(.10,.22),(.08,.08),(.03,0)],G_,12,.02,10.2,0);m.tube([[-.05,9.85,.08],[1.55,9.95,.08]],.035,(PAINT,'#8a2c20'),8);m.solid(-.3,-.16,.3,.16,-1,3)
    w=1.30;H=4.80;n=9;t=np.linspace(0,1,n if not lod else 4);F=lambda v:.10+.10*np.sin(v*5.5)*v;u0,v0,u1,v1=AR[k]
    for sg in(1,-1):
        P=np.array([[(.16+w*u+.05*math.sin(v*4+u),9.86-H*v,F(v)+.03*math.sin(u*5+v*6)*v+sg*.004) for v in t] for u in np.linspace(0,1,5)]);U=np.array([[((u0+(u1-u0)*u) if sg>0 else (u1+(u0-u1)*u),v0+(v1-v0)*v) for v in t] for u in np.linspace(0,1,5)]);n_=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]);m.grid(P,U,(HART,'#ffffff'),flip=(n_[2]>0)!=(sg>0))
    [m.tube([[.16+w*q,9.86-H,F(1)],[.16+w*q+.02,9.86-H-.45,F(1)+.05]],[.05,.02],(CLOTH,'#c8a24e'),6) for q in(.05,.5,.95)];return m
def lan(lod): # stone for a torch bowl beside the way
    m=Mesh(2316,lod);k=(GRAN,GR);m.box(-.30,-.3,-.30,.30,.16,.30,k,.03,.5);a=np.linspace(0,2*PI,9);m.lathe([(.20,.16),(.13,.26),(.12,1.02),(.17,1.12),(.30,1.24),(.32,1.36),(.27,1.40),(.0,1.34)],k,8);m.solid(-.3,-.3,.3,.3,-1,1.5);return m
# ---- the altars of the first farmer and of the first silk
def snd(lod): # 23 feet square, 2 feet 7 inches high, steps on four sides
    m=Mesh(2317,lod);rg=m.rg;s=3.55;h=.83;tier(m,-s,s,-s,s,h,0,rg,cap=.22);n=2 if lod else 1;m.quad([-s+.36,h-.012,s-.36],[s-.36,h-.012,s-.36],[s-.36,h-.012,-s+.36],[-s+.36,h-.012,-s+.36],(EARTH2,'#b39f7c'),seg=.5*n)
    for a in range(4):m.push(0,0,0,a*PI/2);m.push(0,0,s);stairs(m,1.45,h,0,rg,n=4,run=.34);m.pop();m.pop()
    m.box(-.42,h-.02,-2.55,.42,h+.10,-1.85,(GRAN,'#cfc6b8'),.02,.5);return m
def snt(lod): # on the day of the rite: awning over the altar, tablets, tables with the vessels
    m=Mesh(2318,lod);y=.83
    for x,z,a,k in((0,-2.3,0,'v:神農氏神位'),(2.4,-.1,-PI/2,'v:后稷氏神位')):seat_(m,x,z,a,y,k)
    for s in(1,-1):Na.candle(m,s*1.1,-1.0,y,1.0)
    tentf(m,y);return m
def snj(lod):m=Mesh(2319,lod);y=.83;seat_(m,0,-2.2,0,y,'v:西陵氏神位');[Na.candle(m,s*1.0,-1.0,y,1.0) for s in(1,-1)];tentf(m,y);return m
def seat_(m,x,z,a,y,k): # tablet on a chair, before it the table with its rows of vessels
    m.push(x,0,z,a);m.box(-.42,y,-.36,.42,y+.10,.36,(FINE,LACB_),.012);m.box(-.36,y+.10,-.30,.36,y+.52,.30,(FINE,LACR_),.012,.5);m.box(-.36,y+.52,-.30,.36,y+1.35,-.25,(FINE,LACR_),.012,.5);m.box(-.17,y+.52,-.16,.17,y+.60,.10,(FINE,LACB_),.01);m.box(-.11,y+.60,-.05,.11,y+1.10,-.01,(FINE,'#c9ae84'),.01);m.push(0,y+.85,-.0085);pict(m,k,.12,.46);m.pop();table(m,0,.95,y,1.9,.80,.52,LACB_)
    if not m.lod:J.vessels(m,-.88,.88,.60,1.30,y+.52)
    m.box(-.7,y,1.65,.7,y+.016,2.15,(MAT,'#d2c084'),.003,.5) if abs(a)<.1 else None;m.pop()
def tentf(m,y): # oiled cloth on eight poles
    W=(CLOTH,'#e8e0cc');h=2.9;R=3.35
    for x in(-R,0,R):
        for z in(-R,R):m.tube([[x,y-.1,z],[x,y+h-(.0 if x else -.55),z]],.045,(FINE,'#8a5a34'),8,seg=1.2)
    n=12 if not m.lod else 4;u=np.linspace(-1,1,2*n+1);v=np.linspace(-1,1,n+1);P=np.array([[(a*(R+.25),y+h+.58*(1-abs(a))-.10*math.sin(abs(a)*PI)*(1-b*b*.3)-.03*math.cos(b*9),b*(R+.25)) for b in v] for a in u]);U=P[...,[0,2]]/1.2;f=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]<0;m.grid(P,U,W,flip=f);m.grid(P-[0,.012,0],U,W,flip=not f)
    for z in(-R-.25,R+.25):m.quad([-R-.25,y+h-.32,z],[R+.25,y+h-.32,z],[R+.25,y+h+.02,z],[-R-.25,y+h+.02,z],(CLOTH,'#2f5a7a'),seg=.5);m.quad([R+.25,y+h-.32,z-.004],[-R-.25,y+h-.32,z-.004],[-R-.25,y+h+.02,z-.004],[R+.25,y+h+.02,z-.004],(CLOTH,'#2f5a7a'),seg=.5)
    m.tube([[0,y+h+.56,-R-.2],[0,y+h+.56,R+.2]],.04,(FINE,'#8a5a34'),8,seg=1.5)
def yst(lod,L): # low wall round an altar: field stone and earth under a coping of tiles
    m=Mesh(2320+int(L),lod);rg=m.rg;h=.78;m.box(-L/2,-.7,-.30,L/2,.0,.30,(STONE,'#a89e90'),0,1)
    if lod:m.box(-L/2,0,-.27,L/2,h,.27,(GRAN,GR),0,.26)
    else:[st2(m,-L/2,L/2,a,b,o,rg) if s>0 else (m.push(0,0,0,PI),st2(m,-L/2,L/2,a,b,o,rg),m.pop()) for s in(1,-1) for a,b,o in((-.12,.28,.30),(.28,.54,.28),(.54,h,.26))]
    Hs.cap(m,L,h,.52);m.solid(-L/2,-.32,L/2,.32,-1,h+.35);return m
def cgd(lod): # low stage of earth between stones, from which the king watched the ploughing
    m=Mesh(2323,lod);rg=m.rg;W,D,h=4.6,3.4,1.25;tier(m,-W,W,-D,D,h,0,rg,cap=.22);m.quad([-W+.38,h-.01,D-.38],[W-.38,h-.01,D-.38],[W-.38,h-.01,-D+.38],[-W+.38,h-.01,-D+.38],(EARTH2,'#ab9a7c'),seg=.8);[(m.push(0,0,0,a),m.push(0,0,o),stairs(m,2.0,h,0,rg,n=6,run=.34),m.pop(),m.pop()) for a,o in((0,D),(PI,D))];return m
def fur(lod,crop): # piece of the royal field, 12 by 9 metres, furrows along x: fresh from the plough, or in young grain
    m=Mesh(2324+crop,lod);rg=m.rg;n=14;nx=25 if not lod else 5;k=8 if not lod else 2;z=np.linspace(-4.5,4.5,n*k+1);x=np.linspace(-6,6,nx);H=np.zeros((nx,len(z)))
    for i,xx in enumerate(x):H[i]=.125+.075*np.cos((z+.035*np.sin(xx*.9))/9*2*PI*n)+(rg.normal(0,.016,len(z)) if not lod else 0)
    H[[0,-1]]=-.06;H[:,[0,-1]]=-.06;P=np.stack([np.tile(x[:,None],(1,len(z))),H,np.tile(z[None],(nx,1))],-1);m.grid(P,P[...,[0,2]]/1.7,(EARTH,'#7a6248' if not crop else '#8d7858'),flip=True)
    if crop and not lod:
        def tuft(q):
            r=np.random.default_rng(2)
            for i in range(5):a=r.uniform(0,6.28);l=r.uniform(.20,.32);d=np.array([math.sin(a)*.10,l,math.cos(a)*.10]);s=np.array([math.cos(a),0,-math.sin(a)])*.010;q.quad(list(-s),list(s),list(d+s*.2),list(d-s*.2),(CLOTH,'#ffffff'),seg=1);q.quad(list(s),list(-s),list(d-s*.2),list(d+s*.2),(CLOTH,'#ffffff'),seg=1)
        O=[(xx+rg.normal(0,.05),.17,-4.5+9*(j+.0)/n+rg.normal(0,.02)) for j in range(1,n) for xx in np.arange(-5.7,5.8,.36)];m.scatter(proto(tuft,'jotuft'),np.array([rotm(rg.uniform(0,6.28))*rg.uniform(.8,1.25) for _ in O]),np.array(O),tint=.18,cols=[lin('#6f8f42')]*len(O))
    return m
def plw(lod): # two black oxen before the plough of the royal field
    import namdae as Nd
    m=Mesh(2326,lod);q=Nd.ox(lod,2327,None)
    for i in range(len(q.c)):c=q.c[i];l=c[:,:3].mean(1,keepdims=True);c[:,:3]=l*np.array([.17,.155,.15])/.55+.010
    for x in(-.55,.55):
        k=m.k;A=np.array([x,0,1.2])
        for a in range(len(q.p)):m.p.append(q.p[a]+A);m.n.append(q.n[a]);m.u.append(q.u[a]);m.c.append(q.c[a]);m.t.append(q.t[a]+k)
        m.k+=q.k;m.inst+=[(e[0],e[1],e[2],e[3]+A,e[4]) for e in q.inst];m.solid(x-.32,.3,x+.32,2.6,-1,1.5)
    w=(PLANK,'#8a6a48');m.tube([[-.98,1.14,1.74],[-.55,1.33,1.74],[0,1.22,1.74],[.55,1.33,1.74],[.98,1.14,1.74]],.05,w,8);m.tube([[0,1.19,1.74],[0,.95,.4],[0,.62,-1.0],[0,.50,-1.55]],.045,w,8);m.tube([[0,.02,-1.35],[0,.50,-1.62],[-.02,1.02,-2.05]],[.05,.05,.04],w,8);m.tube([[-.26,.94,-2.0],[.26,.94,-2.0]],.028,w,7);m.tube([[0,.10,-1.42],[0,.60,-1.05]],.035,w,7);m.push(0,-.02,-1.25,0,.35);m.poly([(-.14,-.16),(.14,-.16),(.10,.18),(0,.30),(-.10,.18)],.05,(BRONZE,'#5a5a5c'),.01) if 0 else m.box(-.13,-.02,-.12,.13,.03,.30,(BRONZE,'#5a5a5c'),.012);m.pop()
    for s in(1,-1):m.tube([[s*.55,.96,2.52],[s*.40,1.12,1.4],[s*.22,1.05,-.6],[s*.2,.96,-1.95]],.010,(MAT,'#a8946a'),5)
    return m
def sbx(lod): # chest with nine kinds of seed, wine jar and bowls for the old farmers who had looked on
    m=Mesh(2328,lod);table(m,0,0,0,1.7,.7,.62,LACR_);m.push(0,.62,0);m.box(-.62,0,-.26,.22,.16,.26,(FINE,'#8a2a20'),.01)
    for i in range(9):x=-.60+.27*(i%3)+.14;z=-.24+.165*(i//3)+.08;m.box(x-.12,.155,z-.070,x+.12,.168,z+.070,(CLOTH,['#d8c078','#a8703a','#e6dcc0','#7a5a3a','#c89848','#b8a878','#8a3a2c','#5a6a3a','#d0b890'][i]),.003,.2)
    m.pop();m.lathe([(0,0),(.16,0),(.24,.14),(.25,.30),(.17,.44),(.13,.48),(.15,.52),(0,.52)],(GLAZE,'#4a3a2c'),18,.50,.62,.0);[m.lathe([(.03,0),(.05,.01),(.075,.05),(.068,.05),(0,.02)],(GLAZE,'#e6ebea'),12,.74,.62,-.2+q*.17) for q in range(3)];m.solid(-.85,-.35,.85,.35,-1,.8);return m
def sil(lod): # silkworms on trays under a roof of straw, open to the air, a basket of mulberry leaves beside it
    import namdae as Nd
    m=Mesh(2329,lod);rg=m.rg;w=(PLANK,'#8a6e50')
    for x in(-2.0,0,2.0):
        for z in(-1.0,1.0):m.tube([[x,-.3,z],[x,2.25,z]],.055,w,8,seg=1.2);m.solid(x-.08,z-.08,x+.08,z+.08,-1,2.2)
    [m.tube([[-2.3,2.22,s],[2.3,2.22,s]],.05,w,8) for s in(1.0,-1.0)];Nd.thatch(m,4.6,2.6,2.42,1.0,ov=.5,col='#a8905e')
    def tray(q):q.lathe([(0,.0),(.44,.0),(.47,.055),(.45,.055),(.43,.015),(0,.015)][::-1],(MAT,'#ffffff'),18)
    O=[];L=[]
    for i,h in enumerate((.45,.95,1.45,1.92)):
        for x0 in(-1.0,1.0):
            [m.tube([[x0-.98,h,z],[x0+.98,h,z]],.025,w,6) for z in(-.75,-.05)]
            for x in(x0-.48,x0+.48):O.append((x,h+.025,-.40));L+=[(x+rg.normal(0,.17),h+.055,-.40+rg.normal(0,.17)) for _ in range(26 if not lod else 0)]
    m.scatter(proto(tray,'jamtray'),np.array([np.eye(3)]*len(O)),np.array(O),tint=.1,cols=[lin('#c8ac74')]*len(O));m.box(-1.95,.4,-.8,1.95,2.0,-.78,(MAT,'#b8a06c'),.0,.6)
    if L:
        lf=proto(lambda q:(q.poly([(0,-.05),(.035,-.02),(.04,.015),(0,.06),(-.04,.015),(-.035,-.02)],.004,(CLOTH,'#ffffff'),0),),'mulleaf');wo=proto(lambda q:q.tube([[-.022,0,0],[-.008,.006,0],[.008,0,0],[.022,.004,0]],[.004,.006,.006,.004],(CLOTH,'#ffffff'),5),'silkw');A=L[::2];B=L[1::2];m.scatter(lf,np.array([rotm(rg.uniform(0,6),-PI/2+rg.normal(0,.3)) for _ in A]),np.array(A),tint=.15,cols=[lin('#4f7a35')]*len(A));m.scatter(wo,np.array([rotm(rg.uniform(0,6))*1.25 for _ in B]),np.array(B)+[0,.012,0],tint=.05,cols=[lin('#eee8d8')]*len(B))
        m.lathe([(0,.02),(.24,.02),(.32,.30),(.33,.42),(.30,.42),(.27,.30)],(MAT,'#a88a54'),16,1.5,0,1.7);C=[(1.5+rg.normal(0,.12),.40+rg.uniform(0,.08),1.7+rg.normal(0,.12)) for _ in range(60)];m.scatter(lf,np.array([rotm(rg.uniform(0,6),-PI/2+rg.normal(0,.5))*1.5 for _ in C]),np.array(C),tint=.15,cols=[lin('#4f7a35')]*len(C))
    m.solid(-1.95,-.85,1.95,.0,-1,2);return m
gnd=Db.gnd
GO=dict(ymh=gnd(2340,[(-29,-30,29,30.6)],[((-1.2,5.9,1.2,27.2),2),((-17,14.0,-1.2,15.2),0),((1.2,14.0,17,15.2),0)],lambda x,z:not(abs(x)<9 and -25<z<1.4)),ymo=gnd(2341,[(-29,-18,29,18)],[((-1.2,-15.4,1.2,14.6),2),((1.2,-1,13.0,.2),0)]),
 ysh=gnd(2342,[(-25,-21.4,23.4,21.4)],[((-4.4,-1.2,20.4,1.2),0),((7.7,-11.8,9.3,-1.2),2),((7.7,1.2,9.3,11.8),2)],lambda x,z:not(-22<x<-7 and abs(z)<6.6)),ysg=gnd(2343,[(-18,-25.4,17.8,17.2),(-4.2,17.2,17.8,27)],[((3.8,-5.2,6.2,23.4),2),((-14.4,-5.2,3.8,-2.8),0)]),
 yna=gnd(2344,[(-22.4,-22.4,22.4,22.4)],[((-.95,4.9,.95,10.8),2),((-.95,12.4,.95,22),2),((-.6,-22,.6,-4.9),2),((4.9,-.6,22,.6),0),((-22,-.6,-4.9,.6),0)],lambda x,z:not(abs(x)<3.2 and abs(z)<3.2)),yja=gnd(2345,[(-15,-13,15,12.2)],[((-.95,4.9,.95,9.7),2),((-.95,11.1,.95,12.1),2)],lambda x,z:not(abs(x)<3.2 and abs(z)<3.2)),yjt=gnd(2346,[(-15,-6.6,15,6.8)],[((-.95,-5.6,.95,6.6),2)]))
KIND=dict(**GO,stl=stl,dgh=dgh,dwt=dwt,hdg=hdg,dsh=dsh,dog=big_gate,nig=nig,sid=sid,eom=eom,nhl=nhl,npa=lambda l:nsd(l,2310,1),npb=lambda l:nsd(l,2311,-1),nst=nst,nbp=nbp,fla=lambda l:flp(l,'v:協天大帝',0),flb=lambda l:flp(l,'v:威鎭華夏',0),lan=lan,
 snd=snd,snt=snt,snj=snj,y10=lambda l:yst(l,10.),y5=lambda l:yst(l,5.),y2=lambda l:yst(l,2.5),cgd=cgd,fua=lambda l:fur(l,0),fub=lambda l:fur(l,1),plw=plw,sbx=sbx,sil=sil)
OWN=set(KIND);RAW=set(GO)|{'stl','dgh','nhl','dwt','hdg','eom','fla','flb','lan','snd','y10','y5','y2','cgd','fua','fub','plw','sbx','sil','snt','snj'};DULL=set();SHR={'dsh','npa','npb','nst','dog','nig','nbp'}
KEEP=Nb.KEEP+('lamel','jotuft','jamtray','mulleaf','silkw','cover_b','under_b','hclump')
def build(kind='dgh',lod=0): # paint and wear as in dongbu.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
