# the people of the crossroads and the stream
from heads import mac
import numpy as np
WIDE=([0,.25,.55,.85,1.1],[.075,.10,.17,.24,.25]);MID=([0,.25,.6,.9,1.1],[.072,.075,.085,.085,.08]);NAR=([0,.3,.7,1,1.1],[.066,.056,.050,.046,.046])
RAMIE='#e9e4d6';HEMP='#cdbf9f';COT='#ded6c2'
ROBE=dict(hem=.20,flare=.20,fp=1.0,ease=.024,bag=WIDE,v=.15,cuff=.99)
JACK=dict(hem=-.52,flare=.035,ease=.024,bag=MID,v=.145);WJ=dict(hem=-.235,flare=.012,ease=.014,bag=NAR,v=.10)
DAN=dict(hem=.17,flare=.19,fp=1.0,ease=.026,bag=WIDE,v=.045,cuff=.99)
SPEC={
 'yangban':dict(sex='M',ht=1.67,w={**mac('male','young'),'head/head-oval':.5,'nose/nose-hump-incr':.2,'chin/chin-width-decr':.2},skin='ym',beard=1,brow=1,tone=1.02,mo='walk',frames=32,mopt=dict(gait='yangban',am=1.0,swing=9,armR='belly'),curl=(42,52,34),top=ROBE,pants=.92,tcol='#e6e6e0',pcol='#e8e4d8',hat='gat',belt='#5c1f2c',shoe='hye',fan='R'),
 'porter':dict(sex='M',ht=1.62,w={**mac('male','young','max','average',.7),'head/head-square':.30,'cheek/l-cheek-bones-incr':.35},skin='mm',beard=1,brow=2,tone=.80,mo='walk',frames=32,mopt=dict(gait='porter',am=1.2,swing=18),top=JACK,pants=1.0,tcol=HEMP,pcol='#c8bb9e',hat='band',shoe='straw',vest='#4a5a66'),
 'woman':dict(sex='F',ht=1.55,w={**mac('female','young'),'head/head-oval':.55,'mouth/mouth-scale-horiz-decr':.2,'nose/nose-scale-horiz-decr':.2},skin='yf',brow=1,tone=.98,mo='walk',frames=32,mopt=dict(gait='woman',am=.85,swing=11,armR='up'),top=WJ,skirt=dict(),tcol='#e4dcc6',scol='#2c4a74',shoe='straw',load='basket',curl=dict(L=(26,34,24),R=(60,72,30,6))),
 'merchant':dict(sex='M',ht=1.63,w={**mac('male','young','average','max',.6),'head/head-round':.5,'nose/nose-volume-incr':.2},skin='mm',beard=1,brow=1,tone=.94,mo='sit',frames=48,mopt=dict(armL='lap',armR='talk'),top={**JACK,'hem':-.50},pants=1.05,tcol=RAMIE,pcol=RAMIE,hat='gat',shoe=None),
 'buyer':dict(sex='M',ht=1.65,w={**mac('male','young','min','average'),'head/head-rectangular':.35},skin='ym',beard=0,brow=2,tone=.92,mo='stand',frames=48,mopt=dict(armR='talk'),top=ROBE,pants=.92,tcol='#cfd6d4',pcol='#e4dfd0',hat='gat',belt='#27364a',shoe='hye'),
 'elder':dict(sex='M',ht=1.60,w={**mac('male','old'),'head/head-oval':.4,'nose/nose-point-down':.2},skin='om',beard=3,brow=2,grey=1,tone=.94,mo='stand',frames=48,mopt=dict(armR='cane',armL='back',lean=1.0),curl=(48,58,38),top=ROBE,pants=.90,tcol='#ece9e0',pcol='#e8e4d8',hat='gat',belt='#3c3a34',shoe='hye',cane='R'),
 'servant':dict(sex='M',ht=1.61,w={**mac('male','young','average','min',.6),'head/head-triangular':.25,'nose/nose-scale-vert-incr':.25,'macrodetails/asian-male-old':.25},skin='mm',beard=2,brow=1,tone=.82,mo='stand',frames=48,mopt=dict(armL='belly',armR='belly'),top=JACK,pants=1.0,tcol='#b9a987',pcol='#b3a483',hat='band',shoe='straw'),
 'vendor':dict(sex='F',ht=1.53,w={**mac('female','young','max','average',.3),'head/head-oval':.2,'cheek/l-cheek-bones-incr':.3,'macrodetails/asian-female-old':.3},skin='mf',brow=2,tone=.86,mo='stand',frames=48,mopt=dict(armR='talk',armL='belly'),top=WJ,skirt=dict(),tcol='#d8ccae',scol='#6a6a5c',shoe='straw',apron='#d9cfb6',scarf='#e6dfcd'),
 'lady':dict(sex='F',ht=1.56,w={**mac('female','young','average','max',.35),'head/head-round':.35},skin='yf',brow=1,tone=1.03,mo='stand',frames=48,mopt=dict(armL='belly',armR='belly',lean=.9),top=WJ,skirt=dict(hem=.03),tcol='#e8e2cc',scol='#7a2c38',cuffc='#3a4a7a',shoe='hye'),
 'boy':dict(sex='C',ht=1.24,w={**mac('male','child'),'head/head-round':.2},skin='ym',brow=1,tone=1.0,mo='walk',frames=32,mopt=dict(gait='boy',am=1.15,swing=20),top={**JACK,'hem':-.42},pants=1.0,tcol='#dfd6bc',pcol='#cfc6ae',shoe='straw',vest='#39507a'),
 'washer':dict(sex='F',ht=1.53,w={**mac('female','young','max','average',.4),'head/head-round':.25,'macrodetails/asian-female-old':.35},skin='mf',brow=1,tone=.84,mo='wash',frames=48,mopt={},curl=(48,58,38),top=WJ,skirt=dict(hem=.10),tcol='#e2dac4',scol='#4a5a68',shoe='straw',scarf='#efe8d6',paddle='R'),
 # students of the academy: the movement and cloth of three people above, with the black cloth cap
 'student':dict(sim='buyer',hat='yugeon',tcol='#e6e6e0',belt='#1c1c22'),
 'studentw':dict(sim='yangban',hat='yugeon',tcol='#e6e6e0',belt='#1c1c22',fan=None),
 'reader':dict(sim='merchant',hat='yugeon'),
 # ---- the palace
 'guard':dict(set='pal',sex='M',ht=1.68,w={**mac('male','young','max','average',.55),'head/head-square':.35,'nose/nose-volume-incr':.1},skin='mm',beard=1,brow=2,tone=.88,mo='stand',frames=48,mopt=dict(armR='cane',lean=.8),curl=(48,58,38),top=dict(hem=.30,flare=.15,fp=1.1,ease=.022,bag=NAR,v=.13,cuff=.98),pants=.95,tcol='#a53a28',vest='#26303f',pcol='#1b191b',tie='#1b191b',hat='jeonrip',belt='#2d568c',sash=1,shoe='boot',spear='R'),
 'official':dict(set='pal',sex='M',ht=1.66,w={**mac('male','young'),'head/head-oval':.3,'macrodetails/asian-male-old':.35},skin='om',beard=2,brow=1,grey=.25,tone=1.0,mo='stand',frames=48,mopt=dict(armL='belly',armR='belly',lean=.7),top=DAN,pants=.90,tcol='#b8aaa4',pcol='#17161a',tie='#17161a',hat='samo',hoop=1,badge=1,shoe='boot',round=1),
 'officialw':dict(set='pal',sex='M',ht=1.67,w={**mac('male','young'),'head/head-rectangular':.3,'nose/nose-hump-incr':.25},skin='ym',beard=1,brow=1,tone=1.0,mo='walk',frames=32,mopt=dict(gait='yangban',am=.9,swing=7,armL='belly',armR='belly'),top=DAN,pants=.90,tcol='#b8aaa4',pcol='#17161a',tie='#17161a',hat='samo',hoop=1,badge=1,shoe='boot',round=1),
 'eunuch':dict(set='pal',sex='M',ht=1.67,w={**mac('male','young','min','max',.25),'head/head-round':.4,'macrodetails/asian-male-old':.45,'chin/chin-width-decr':.2},skin='om',beard=0,brow=1,grey=.1,tone=1.06,mo='walk',frames=32,mopt=dict(gait='yangban',am=.8,swing=6,armL='belly',armR='belly',lean=1),top=DAN,pants=.90,tcol='#4f7a5a',pcol='#17161a',tie='#17161a',hat='samo',hoop=1,shoe='boot',round=1),
}
from hcrowd import specs as _s
SPEC.update(_s(ROBE,JACK,WJ,WIDE,MID,NAR,RAMIE,HEMP,COT))
from hmin import specs as _m;from hcrowd import F_ as _f
SPEC.update(_m(ROBE,JACK,WJ,WIDE,MID,NAR,DAN,HEMP,_f))
from htem import specs as _t
SPEC.update(_t(ROBE,WIDE,_f))
for _k in('student','studentw','reader','potter','baler','brusher','bundler','greener','eater2','leafman','spearman','bearer2','clerk2','rider2','warder','scribe','held','accused','uinyeo','abbot','monkr','monkh','woodmonk','novice','nunw'):SPEC[_k]={**SPEC[SPEC[_k]['sim']],**SPEC[_k]}
