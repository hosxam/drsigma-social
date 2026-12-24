"""a hose with a knot in it; a bulge of water arrives and stops"""
import sys,math;sys.path.insert(0,'/home/claude/px/vid/oldscar')
from rend import *
A_='/home/claude/px/vid/oldscar/a/'
def one(bul=-1.,amp=1.,tight=0.,aon=14):
    t=np.linspace(-2.62,2.62,900);x=t**3-3*t;y=t**4-4*t*t;z=(t**5-10*t)*.16
    k=lerp(1.,.86,tight);P=np.stack([150+x*29*k,300-y*25*k,z*17],1);P=np.stack([gf(P[:,i],5,mode='nearest') for i in range(3)],1);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,d[-1],900);P=np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1);q=u/u[-1];Q0=np.interp(np.interp(-1.98,np.linspace(-2.62,2.62,900),np.arange(900)),np.arange(900),d)/d[-1];bul=bul*Q0 if bul>=0 else bul
    r=np.full(900,18.)-3.0*np.exp(-((q-.5)/.22)**4);r=r+15*amp*np.exp(-((q-bul)/.030)**2)*(bul>=0);S=Scene();S.tube(P,r,1,k=40);o=S.cast(aon=aon,aol=40);A=o['A'];m=o['m'];n2=vn(np.nan_to_num(o['P']),.4,3)
    ht=1.2*np.abs(np.sin(A[...,0]*.42+A[...,1]*2))+.6*np.abs(np.sin(A[...,0]*.42-A[...,1]*2));v=light(o['N'],o['ao'],ht,.4,.14,.60)+.02*n2;st=(np.cos(A[...,1]*1-.8)>.90);pid=np.where(m,1,0);pid[m&st]=2;e=edges(o['P'],m,5.);return dict(pid=pid.astype(np.uint8),v=(np.clip(v,0,1)*255).astype(np.uint8),e=e)
lerp=lambda a,b,k:a+(b-a)*k
PAL={1:hx('04202a 083a48 0e5868 1a7a88 2e9ea6 58c0c0 94dcd6 d0f2ec ffffff'),2:hx('4a2604 7c4a0a b87818 e6a82e fccc5a ffe89a fffae0')}
if __name__=='__main__':
    o=[one()]+[one(b,1.,0) for b in np.linspace(.35,1.,8)]+[one(1.03,1.+.18*k,.5*k) for k in(1,2,3)];pickle.dump(o,open(A_+'knot.pkl','wb'));I=[]
    for i in(0,4,8,11):a=color(o[i]['pid'],o[i]['v']/255.,PAL);a[o[i]['pid']==0]=(70,40,50);a[o[i]['e']]=(4,10,16);I.append(a)
    cv2.imwrite(A_+'../t/knot.png',np.concatenate(I,1)[...,::-1])
