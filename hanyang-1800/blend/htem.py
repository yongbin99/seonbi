"""People of the temples outside the walls (set 'tem' -> data/tfolk.png): monks, nuns, a novice.
Grey and hemp-coloured robes with wide sleeves and the red shoulder robe are recorded for the time; faces and builds are made up."""
from heads import mac
def specs(ROBE,WIDE,F_):
    M=lambda age='young',mus='average',wt='average',k=1.,**f:{**mac('male',age,mus,wt,k),**F_(f)};W=lambda age='young',mus='average',wt='average',k=1.,**f:{**mac('female',age,mus,wt,k),**F_(f)}
    P=dict(set='tem',sex='M',frames=48,mo='stand',bald=1,brow=1,beard=0,hat=None,shoe='straw',pants=.95,pcol='#a8a498',tie='#8c887c');Q={**P,'sex':'F','brow':1}
    J=dict(hem=.13,flare=.19,fp=1.0,ease=.026,bag=([0,.25,.55,.85,1.1],[.080,.12,.20,.28,.29]),v=.135,cuff=1.0);K='#8e3022'
    return {
     'monk':{**P,'ht':1.66,'w':M('young','average','average',.6,head_oval=.35,nose_hump_incr=.25,cheek_bones_incr=.25),'skin':'mm','tone':.92,'mo':'walk','frames':32,'mopt':dict(gait='yangban',am=.85,swing=7,armL='belly',armR='belly'),'curl':(36,44,30),'top':J,'tcol':'#8d8b84','collar':'#8d8b84','kasaya':K},
     'monkp':{**P,'ht':1.63,'w':M('old','average','average',.5,head_round=.35,nose_volume_incr=.25,cheek_volume_decr=.2),'skin':'om','tone':.94,'mopt':dict(armL='pray',armR='pray',lean=.5),'curl':(6,8,6),'top':J,'tcol':'#9a978d','collar':'#9a978d','kasaya':K},
     'nun':{**Q,'ht':1.54,'w':W('young','average','average',.5,head_oval=.5,nose_scale_horiz_decr=.2),'skin':'mf','tone':.96,'mo':'walk','frames':32,'mopt':dict(gait='woman',am=.8,swing=9,armL='belly'),'curl':(34,42,30),'top':J,'tcol':'#a8a59a','collar':'#a8a59a','hat':'songnak'},
     'nunp':{**Q,'ht':1.55,'w':W('young','average','min',.5,head_round=.3,cheek_bones_incr=.25,chin_width_decr=.2),'skin':'yf','tone':1.0,'mopt':dict(armL='pray',armR='pray',lean=.6),'curl':(6,8,6),'top':J,'tcol':'#98968d','collar':'#98968d','kasaya':K},
     'nuns':{**Q,'ht':1.53,'w':W('old','average','average',.5,head_oval=.3,cheek_volume_decr=.3),'skin':'of','tone':.94,'mo':'sit','mopt':dict(armL='lap',armR='lap'),'top':{**J,'hem':.30},'tcol':'#a29f95','collar':'#a29f95','shoe':None,'kasaya':K},
     # the bodies and clothes of others with shaven heads and grey cloth
     'abbot':dict(sim='elder',set='tem',bald=1,beard=0,hat=None,tcol='#8a877d',collar='#8a877d',pcol='#a8a498',tie='#8c887c',belt=None,shoe='straw',kasaya=K,tone=.95),
     'monkr':dict(sim='councillor',set='tem',bald=1,beard=0,hat=None,hoop=0,badge=0,round=0,tcol='#93908a',collar='#93908a',pcol='#a8a498',tie='#8c887c',shoe=None,kasaya=K,skin='mm',tone=.92),
     'monkh':dict(sim='monk',hat='satgat',kasaya=None,skin='ym',tone=.86,tcol='#a19c8e',collar='#a19c8e'),
     'woodmonk':dict(sim='carrier',set='tem',bald=1,beard=0,hat='band',skin='ym',tone=.84,back='wood',tcol='#a09b8c',vest='#7d7a70',pcol='#9a9588'),
     'novice':dict(sim='boy',set='tem',bald=1,tcol='#a8a498',vest='#8a877d',pcol='#9f9b8e',hat=None),
     'nunw':dict(sim='nun',hat=None,skin='of',tone=.92,tcol='#918e84',collar='#918e84',kasaya=K),
    }
