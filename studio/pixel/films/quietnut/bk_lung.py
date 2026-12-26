import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px']
import organ as O,pickle,numpy as np
from organ import *
OUT='/home/claude/px/vid/quietnut/'
VW=dict(w=300,h=520,ext=.49,cen=(.004,.52,.0),yaw=0,pitch=2)
SEG='bronchopulmonary|hilum';TUB='bronchus|basal$|cartilage_of_the_(tertiary|lobar)'
def lung(sd,k):
    s=-1 if sd=='R' else 1
    def f(v,n=None):
        v=np.array(v,float);y=v[:,1];w=np.clip((.57-y)/.19,0,1);v[:,1]=y-.036*k*w
        x=v[:,0];hx=s*.02;d=(x-hx)*s;v[:,0]=hx+s*d*(1+.13*k*(.45+.55*np.clip((.62-y)/.15,0,1)));v[:,2]*=1+.08*k;return v
    return f
side=lambda sd:'(?i)(right.*(broncho|segment)|hilum.*_R$)' if sd=='R' else '(?i)(left.*(broncho|segment)|hilum.*_L$)'
if __name__=='__main__':
    a=int(sys.argv[1]);t=lambda d:{q:d[q] for q in('im','m','pid')}|dict(z=d['P'][...,2].astype(np.float32));o={}
    pn=lambda sd:'VH_M_(right.*segment|hilum.*_R$)' if sd=='R' else 'VH_M_(left.*segment|hilum.*_L$)'
    n=9 if a>8 else 2
    for sd in 'RL':o[sd]=[t(sprite([('lung',pn(sd),'lung','lung',lung(sd,k))],aon=a,**VW)) for k in np.linspace(0,1,n)]
    tb=[('trachea','.','cart','tube'),('bronchus','.','cart','tube'),('lung','(bronchus|basal|_[RL])$(?<!hilum_R)(?<!hilum_L)','cart','tube')]
    tb=[('trachea','.','cart','tube'),('bronchus','.','cart','tube'),('lung','VH_M_((right|left)_(?!.*segment).*|bronchus|cartilage.*)$','cart','tube')]
    d=sprite(tb,aon=a,**VW);o['tree']=t(d);px=d['pix']
    d=sprite([('larynx','.','cart','cartilage')],aon=a,**VW);o['lar']=t(d)
    # tall close view: voice box, windpipe, fork
    TV=dict(w=360,h=1120,ext=.30,cen=(.004,.655,.0),yaw=0,pitch=2)
    d=sprite([('trachea','.','cart','tube'),('bronchus','.','cart','tube')],aon=a,**TV);o['ttr']=t(d)|dict(s=1120/.30)
    print({n:[round(float(q)) for q in d['pix'](np.concatenate([m.vertices for nn,m in O._load(f) if nn==n]).mean(0))] for f,n in(('trachea','VH_M_carina'),('bronchus','VH_M_right_main_bronchus'),('bronchus','VH_M_left_main_bronchus'),('trachea','VH_M_trachea'))})
    for f in('trachea','bronchus','larynx'):
        for n_,m in O._load(f):print(n_,np.round(m.bounds,3).tolist())
    d=sprite([('larynx','.','cart','cartilage')],aon=a,**TV);o['tlar']=t(d)
    d=sprite([('lung','VH_M_(right.*segment|left.*segment|hilum.*)$','lung','lung',lambda v:lung('R',.2)(v))],aon=a,**TV);o['tlu']=t(d)
    for n_,m in O._load('bronchus'):print(n_,'px',[round(float(q)) for q in px(np.asarray(m.vertices).mean(0))])
    pickle.dump(o,open(OUT+'a/lung.pkl','wb'));import cv2
    f=lambda d:np.where(d['m'][...,None],d['im'],60).astype(np.uint8)
    A=np.concatenate([f(o[k][-1]) for k in 'RL']+[f(o[k][0]) for k in 'RL']+[f(o['tree']),f(o['lar'])],1);B=np.concatenate([f(o[k]) for k in('ttr','tlar','tlu')],1)
    h=max(A.shape[0],0);P=np.zeros((1120,A.shape[1]+B.shape[1],3),np.uint8);P[:h,:A.shape[1]]=A;P[:,A.shape[1]:]=B;cv2.imwrite(OUT+'p2.png',P[...,::-1])
