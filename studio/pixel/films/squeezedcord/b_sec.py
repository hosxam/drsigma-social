"""bakes the section states of the film: a/sec_*.pkl (list of dict im, mid path of cord, bulge tip)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/squeezedcord')
import sec as S
from sec import *
def bulge(s,b):
    u=(s-SM)/.0165;return b*1e-3*np.where(np.abs(u)<1,np.clip(1-np.abs(u)**2.5,0,1)**.62*(1+.045*np.sin(u*9+1)+.02*np.sin(u*21)),0.)
S.bulge=bulge
lp_=lambda a,b,k:a+(b-a)*k
V=close();SS=np.linspace(SM-.062,SM+.062,60)[::-1]
def st(**a):
    L,v,_=section(V,**a);f,q=cordedge(SS,a.get('b',0.),a.get('e',0.),a.get('lam',0.));mid=np.stack(V.pix(SS,(f+q)/2),-1);tip=[float(z) for z in V.pix(SM,CW-a.get('b',0.)*1e-3)]
    return dict(im=paint(L,v),L=L.astype(np.int8),mid=mid,w=(f-q)/V.px,tip=tip)
def dump(n,o):pickle.dump(o,open(D+f'a/sec_{n}.pkl','wb'));print(n,len(o),flush=True);return o
if __name__=='__main__':
    P=[]
    P+=dump('scl',[st(scl=k) for k in np.linspace(0,1,9)])[::8]
    P+=dump('b',[st(scl=1,b=k*11.2) for k in np.linspace(0,1,12)])[5::6]
    P+=dump('e',[st(scl=1,b=11.2,e=k) for k in np.linspace(0,1,7)])[3::3]
    P+=dump('sur',[st(scl=1,b=lp_(11.2,2.4,max(0,(k-.4)/.6)),e=lp_(.4,.1,k),lam=min(1,k*1.8)) for k in np.linspace(0,1,9)])[4::4] if 1 else []
    P+=dump('rad',[st(scl=1,b=lp_(11.2,2.4,k),e=lp_(.4,0,k)) for k in np.linspace(0,1,9)])[8:]
    W=View(.36,-.045,.52);W2=View(.36,-.045,.52,300,520);L,v,_=section(W,scl=1,b=11.2,e=1);cs=np.linspace(TIP,.55,50);dump('far',[dict(im=paint(L,v),mri=mri(L,v),t8=[float(z) for z in W.pix(SM,CW-.004)])])
    P+=[dict(im=paint(L,v)),dict(im=mri(L,v))];cv2.imwrite(D+'t/sec2.png',np.concatenate([p['im'] for p in P],1)[...,::-1])
