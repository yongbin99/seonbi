"""People of the street of the ministries, for the Unreal version (set 'mkt', left out of the web page): chair bearers, runners, clerks, officials who ride, petitioners.
Dress of the runners (sleeveless black overdress with white lines over a pale jade coat, red club) is recorded; the pointed cap, the clerks' flat cap and the bearers' dress are from general knowledge, faces and builds are made up."""
from heads import mac
def specs(ROBE,JACK,WJ,WIDE,MID,NAR,DAN,HEMP,F_):
    M=lambda age='young',mus='average',wt='average',k=1.,**f:{**mac('male',age,mus,wt,k),**F_(f)};LONG={**JACK,'hem':-.60}
    P=dict(set='mkt',sex='M',frames=48,mo='stand');G={**P,'mo':'walk','frames':32};COAT=dict(hem=.34,flare=.15,fp=1.1,ease=.022,bag=NAR,v=.13,cuff=.98);RIDE={**DAN,'hem':-.60,'flare':.05,'fp':1.}
    OFF=dict(pcol='#17161a',tie='#17161a',hat='samo',hoop=1,badge=1,shoe='boot',round=1,pants=.90)
    return {
     'bearer':{**G,'ht':1.66,'w':M('young','max','average',.8,head_square=.4,nose_width2_incr=.3,cheek_bones_incr=.45,chin_width_incr=.3),'skin':'mm','beard':1,'brow':2,'tone':.78,'mopt':dict(gait='porter',am=.7,swing=6,armL='pole',armR='pole'),'curl':(70,74,44),'top':LONG,'pants':1.0,'tcol':'#cfc4a4','pcol':'#c3b897','hat':'beong','shoe':'straw','vest':'#2b3038','belt':'#6a5a3a','sling':1},
     'runner':{**G,'ht':1.68,'w':M('young','max','min',.6,head_rectangular=.4,nose_hump_incr=.4,cheek_bones_incr=.35,mouth_angles_down=.3,chin_prominent_incr=.3),'skin':'mm','beard':1,'brow':2,'tone':.84,'mopt':dict(gait='porter',am=.9,swing=12,armR='cane'),'curl':dict(L=(30,38,26),R=(74,82,54)),'top':COAT,'pants':.98,'tcol':'#a9c1bb','pcol':'#d2c8ac','hat':'kkal','shoe':'straw','vest':'#1c1c22','grid':1,'belt':'#3a3a44','club':'R'},
     'clerk':{**G,'ht':1.64,'w':M('young','min','average',.6,head_oval=.4,nose_scale_vert_incr=.35,nose_width1_decr=.3,cheek_volume_decr=.3,chin_width_decr=.3),'skin':'ym','beard':1,'brow':1,'tone':.96,'mopt':dict(gait='yangban',am=.8,swing=6,armL='hold',armR='hold'),'curl':(40,48,32),'top':DAN,'pants':.90,'tcol':'#5c6a78','pcol':'#e0dac8','hat':'pyeong','belt':'#1c1c22','shoe':'hye','round':1,'box':1},
     'groom':{**G,'ht':1.61,'w':M('young','average','min',.8,head_diamond=.4,nose_volume_incr=.35,cheek_volume_decr=.4,mouth_scale_horiz_incr=.35),'skin':'om','beard':1,'brow':1,'tone':.76,'mopt':dict(gait='porter',am=1.,swing=15,armR='lead'),'curl':dict(L=(26,34,24),R=(66,70,44)),'top':JACK,'pants':1.02,'tcol':'#b8ab88','pcol':'#c8bc9a','hat':'paeraengi','shoe':'straw'},
     'minister':{**P,'ht':1.64,'w':M('old','average','max',.5,head_round=.4,nose_volume_incr=.25,cheek_volume_incr=.2),'skin':'om','beard':3,'grey':.7,'brow':2,'tone':.98,'mo':'chair','mopt':dict(armL='lap',armR='lap'),'top':{**DAN,'hem':.14},**OFF,'tcol':'#c08a88'},
     'councillor':{**P,'ht':1.62,'w':M('old','min','average',.6,head_oval=.45,nose_point_down=.35,cheek_volume_decr=.35),'skin':'om','beard':3,'grey':.95,'brow':2,'tone':1.0,'mo':'sit','mopt':dict(armL='lap',armR='lap'),'top':{**DAN,'hem':.30},**OFF,'tcol':'#c08a88'},
     'rider':{**P,'ht':1.66,'w':M('young','average','average',.6,head_rectangular=.4,nose_hump_incr=.3,chin_width_incr=.2),'skin':'mm','beard':2,'grey':.05,'brow':1,'tone':.96,'mo':'ride','mopt':dict(armL='rein',armR='rein'),'curl':(66,70,44),'top':RIDE,**OFF,'pants':1.0,'tcol':'#3f6b4a'},
     'pleader':{**P,'ht':1.60,'w':M('old','average','min',.6,head_triangular=.3,cheek_volume_decr=.5,nose_hump_incr=.3,mouth_angles_down=.4),'skin':'om','beard':2,'grey':.5,'brow':2,'tone':.82,'mo':'kneel','mopt':dict(armL='offer',armR='offer'),'curl':(30,34,24),'top':{**JACK,'hem':-.50},'pants':1.05,'tcol':'#d6cdb0','pcol':'#cbc1a2','hat':'band','shoe':'straw','paper':1},
     'bower':{**P,'ht':1.63,'w':M('young','average','average',.7,head_oval=.3,nose_width2_incr=.3,cheek_bones_incr=.3),'skin':'mm','beard':1,'brow':1,'tone':.84,'mo':'bow','mopt':dict(armL='clasp',armR='clasp'),'top':LONG,'pants':1.0,'tcol':'#d8ceb0','pcol':'#c9bf9f','hat':'paeraengi','shoe':'straw'},
     # the same bodies and clothes with other heads, colours and things to carry
     'leafman':dict(sim='runner',skin='ym',beard=0,tone=.86,hat='beong',grid=0,tcol='#cabf9e',vest='#33414e',club=None,leaf='R',belt='#6a5a3a'),
     'spearman':dict(sim='runner',skin='om',beard=2,tone=.80,hat='jeonrip',grid=0,tcol='#a53a28',vest='#26303f',club=None,spear='R',belt='#2d568c',shoe='boot',pcol='#1b191b'),
     'bearer2':dict(sim='bearer',skin='om',beard=2,grey=.15,tone=.74,tcol='#bdb08c'),
     'clerk2':dict(sim='clerk',skin='om',beard=2,grey=.35,tone=.90,box=2,tcol='#3e4650'),
     'rider2':dict(sim='rider',skin='om',beard=3,grey=.3,tone=.98,tcol='#c08a88'),
     'warder':dict(sim='guard',curl=dict(L=(26,34,24),R=(74,82,54)),skin='om',beard=2,tone=.82,hat='kkal',tcol='#a9c1bb',vest='#1c1c22',grid=1,sash=0,belt='#3a3a44',spear=None,club='R',shoe='straw',pcol='#d2c8ac'),
     # Jungchon: a man held in the gaol, one under questioning, a woman physician of the clinic
     'held':dict(sim='squatter',hat=None,tone=.86,tcol='#cfc6b0',pcol='#c6bca4',grey=.05,vest=None),
     'accused':dict(sim='minister',skin='mm',beard=2,grey=.1,tone=.92,hat='band',hoop=0,badge=0,belt='#d8d0bc',tie='#d8d0bc',tcol='#dcd5c4',pcol='#d6cebb',shoe='straw'),
     'uinyeo':dict(sim='lady',set='mkt',hat='garima',tcol='#dfe3c8',scol='#35507c',cuffc='#dfe3c8'),
     'scribe':dict(sim='official',skin='ym',beard=1,grey=0.,tone=.96,hat='pyeong',hoop=0,badge=0,belt='#1c1c22',tcol='#5c6a78',shoe='hye',pcol='#e0dac8'),
    }
