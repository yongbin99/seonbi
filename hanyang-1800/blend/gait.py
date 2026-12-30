import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# walking: leg angles over one stride solved so that the planted foot stays where it is -> gait.json
import numpy as np,json
from scipy.optimize import least_squares
N=32;R=np.radians;u=np.arange(N)/N
tab=lambda A,t:np.interp((t%1)*len(A),np.arange(len(A)+1),list(A)+[A[0]])
HIP=[27,24,16,6,-5,-13,-6,14,26,30];KNE=[5,15,17,11,8,18,42,60,46,14];ANK=[0,-5,2,7,10,6,-14,-6,0,1]
def solve(th,sh,ah,back,fore,stride,am,kn=1.):
    p0=np.r_[tab(HIP,u)*am,tab(KNE,u)*kn,tab(ANK,u),np.zeros(16)];v=stride/N;G=th+sh+ah
    A=np.clip(np.minimum(u/.02+.6,(.40-u)/.06),0,1);B=np.clip(np.minimum((u-.08)/.05,(.60-u)/.03+.4),0,1) # heel down, toe down
    def geo(x):
        h,k,a=R(x[:N]),R(x[N:2*N]),R(x[2*N:3*N]);H=np.tile(x[3*N:],2)*.01-.030*am;ax,ay=th*np.sin(h)+sh*np.sin(h-k),-(th*np.cos(h)+sh*np.cos(h-k))+G+H;p=h-k+a;c,s=np.cos(p),np.sin(p)
        return (ax-back*c+ah*s,ay-back*s-ah*c),(ax+fore*c+ah*s,ay+fore*s-ah*c)
    def f(x):
        (hx,hy),(tx,ty)=geo(x);d=lambda z:np.roll(z,-1)-z;W=lambda w:np.minimum(w,np.roll(w,-1));sw=(u>.62)&(u<.985)
        cl=.012+.018*np.sin(np.clip((u-.62)/.365,0,1)*np.pi)
        return np.r_[A*hy*400,B*ty*400,W(A)*(d(hx)+v)*500,W(B)*(d(tx)+v)*500,np.minimum(hy,0)*400,np.minimum(ty,0)*400,np.where(sw,np.minimum(ty-cl,0),0)*300,np.where(sw,np.minimum(hy-cl,0),0)*300,(x[:3*N]-p0[:3*N])*np.repeat([.10,.06,.08],N),np.concatenate([np.roll(q,1)-2*q+np.roll(q,-1) for q in(x[:N],x[N:2*N],x[2*N:3*N])])*np.repeat([.22,.10,.12],N),np.minimum(x[N:2*N]-3,0)*2,(np.roll(x[3*N:],1)-2*x[3*N:]+np.roll(x[3*N:],-1))*.8,x[3*N:]*.15]
    s=least_squares(f,p0,max_nfev=60);x=s.x;(hx,hy),(tx,ty)=geo(x);W=np.minimum
    sl=np.r_[(np.roll(hx,-1)-hx+v)[W(A,np.roll(A,-1))>.9],(np.roll(tx,-1)-tx+v)[W(B,np.roll(B,-1))>.9]]
    print('slip mm %.1f  contact mm %.1f  hip %.0f..%.0f knee %.0f..%.0f bob mm %.0f'%(np.abs(sl).max()*1e3,max(np.abs(hy[A>.9]).max(),np.abs(ty[B>.9]).max())*1e3,x[:N].min(),x[:N].max(),x[N:2*N].min(),x[N:2*N].max(),np.ptp(x[3*N:])*10));return dict(hip=x[:N].round(2).tolist(),knee=x[N:2*N].round(2).tolist(),ank=x[2*N:3*N].round(2).tolist())
G=dict(yangban=solve(.408,.402,.080,.057,.170,1.12,.88),porter=solve(.398,.392,.078,.055,.166,1.24,1.),woman=solve(.359,.369,.073,.040,.158,.92,.80),boy=solve(.292,.310,.058,.043,.128,.96,1.02))
json.dump(G,open(ROOT+'/blend/gait.json','w'))
