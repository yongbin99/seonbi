import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# builds every costume body and head -> jongno/data/people.bin  (python3 tools/build_people.py [preview])
import sys,os,time,pickle;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ProcessPoolExecutor
DK=(.10,.095,.09);BK=((.11,.10,.095),'plain');INK=(.10,.11,.13);WH=(.95,.93,.87)
B={ # body: options for costume.make. colours None come from per-person slots: top, bot, acc
 'Pdown':dict(arm='down',sleeve='mid',botslot='bot'),'Pvest':dict(arm='down',sleeve='mid',botslot='bot',vest=1),'Phold':dict(arm='hold',sleeve='mid',botslot='bot'),'Pcarry':dict(arm='carry',sleeve='narrow',botslot='bot'),
 'Rdown':dict(arm='down',sleeve='mid',robe=.34,belt=('sash',0),botcol=WH,shoe=BK),
 'Ydown':dict(arm='down',sleeve='wide',robe=.17,belt=('cord',0),botcol=WH,shoe=BK),'Yhold':dict(arm='hold',sleeve='wide',robe=.17,belt=('cord',0),botcol=WH,shoe=BK),
 'Sdown':dict(arm='down',sleeve='wide',robe=.17,belt=('cord',0),collar=INK,cuff=INK,cuffat=.94,botcol=WH,shoe=BK),
 'Ofront':dict(arm='front',sleeve='wide',robe=.13,round=1,ties=0,belt=('court',(.10,.09,.09)),badge='hak',botcol=WH,shoe=BK),
 'Shold':dict(arm='hold',sleeve='narrow',robe=.42,vest=2,belt=('sash',0),slvcol=(.50,.13,.11),botcol=WH,shoe=BK,vestcol=(.10,.13,.20)),'Sbow':dict(arm='bow',sleeve='narrow',robe=.42,vest=2,belt=('sash',0),slvcol=(.50,.13,.11),botcol=WH,shoe=BK,vestcol=(.10,.13,.20)),
 'Mdown':dict(arm='down',sleeve='wide',robe=.17,kasa=1,botcol=(.62,.60,.57)),
 'Wgrap':dict(arm='grap',bare=1,barefoot=1,botslot='bot'),
 'Fdown':dict(body='F',arm='down',sleeve='fem',apron=1),'Fup':dict(body='F',arm='up',sleeve='fem'),'Ffront':dict(body='F',arm='front',sleeve='fem',gcolr=(.42,.10,.24),collar=(.42,.10,.24)),'Fdang':dict(body='F',arm='front',sleeve='fem',long=1,gcolr=(.52,.12,.14)),'Fjang':dict(body='F',arm='front',sleeve='fem',jang=1),
 'Gdown':dict(body='C',arm='down',sleeve='fem',fem=1,gcolr=(.52,.12,.14),collar=(.52,.12,.14)),'Bdown':dict(body='C',arm='down',sleeve='narrow',kid=1,vest=1,botslot='bot',gaiter=0),
 'KsLap':dict(arm='lap',sit=1,sleeve='wide',robe=1,round=1,ties=0,belt=('court',(.45,.06,.05)),badge='yongbo',botslot='top'),'OsLap':dict(arm='lap',sit=1,sleeve='wide',robe=1,round=1,ties=0,belt=('court',(.10,.09,.09)),badge='hak',botslot='top'),'OsRead':dict(arm='read',sit=1,sleeve='wide',robe=1,round=1,ties=0,belt=('court',(.10,.09,.09)),badge='hak',botslot='top'),
 'RsLap':dict(arm='lap',sit=1,sleeve='mid',robe=1,belt=('sash',0),botslot='top'),'YsHold':dict(arm='hold',sit=1,sleeve='wide',robe=1,belt=('cord',0),botslot='top'),'YsRead':dict(arm='read',sit=1,sleeve='wide',robe=1,belt=('cord',0),botslot='top'),'SsRead':dict(arm='read',sit=1,sleeve='wide',robe=1,belt=('cord',0),collar=INK,cuff=INK,cuffat=.94,botslot='top'),
 'PsLap':dict(arm='lap',sit=1,sleeve='mid',botslot='bot'),'MsFront':dict(arm='front',sit=1,sleeve='wide',robe=1,kasa=1,botslot='top'),
 'FsLap':dict(body='F',arm='lap',sit=1,sleeve='fem'),'GsLap':dict(body='C',arm='lap',sit=1,sleeve='fem',fem=1,gcolr=(.52,.12,.14),collar=(.52,.12,.14))}
def body(k):
    from costume import make
    t=time.time();o={'body':'M',**B[k]}
    try:M,J,x,S,p=make(o)
    except Exception as e:
        import traceback;return k,None,None,traceback.format_exc()
    return k,M.p,J,time.time()-t
def head(h):
    from heads import HEADS,build_head,cap,topknot,bun,braid,beard
    H=build_head(h);sx=HEADS[h][0];H.xx=H.x;n=len(H.p);cap(H,{'M':'m','F':'f','C':'c'}[sx])
    if sx=='M':topknot(H)
    elif sx=='F':bun(H)
    else:braid(H)
    for p in H.p[n:]:p['grp']=1
    n=len(H.p)
    if H.beardk:beard(H,H.beardk)
    for p in H.p[n:]:p['grp']=2
    return h,H.p,H.J,dict(top=H.top,c=H.c.tolist(),sex=sx)
def allparts(only=None):
    import numba;t=time.time()
    from heads import HEADS
    with ProcessPoolExecutor(4) as ex:
        hs=ex.map(head,HEADS);bs=ex.map(body,[k for k in B if not only or k in only]);hd={h:(p,J,m) for h,p,J,m in hs};bd={}
        for k,p,J,e in bs:
            if p is None:print(k,e);continue
            bd[k]=(p,J)
    print('built',len(bd),len(hd),round(time.time()-t,1));return bd,hd
ROOT_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C1=os.path.join(WORK+'','people.pkl')
if __name__=='__main__':
    bd,hd=allparts(sys.argv[1:]);pickle.dump((bd,hd),open(C1,'wb'));print({k:sum(len(q['t']) for q in v[0]) for k,v in bd.items()});print({k:sum(len(q['t']) for q in v[0]) for k,v in hd.items()})
