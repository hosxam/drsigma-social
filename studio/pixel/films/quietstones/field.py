"""the bag as one tapering tube: axis samples and radii in near-view pixels; sq 0 relaxed .. 1 squeezed; bk 1 = way out shut"""
import numpy as np,pickle
from scipy.interpolate import CubicSpline
Q='/home/claude/px/vid/quietstones/'
_p=pickle.load(open(Q+'a/liv.pkl','rb'))['near']['p']
_c=lambda C,n:CubicSpline(np.linspace(0,1,len(C)),np.array(C,float))(np.linspace(0,1,n))
_ax=_c(_p['ax'],64);_r0=np.interp(np.linspace(0,1,64),np.linspace(0,1,90),_p['r'])
_ax=_ax[_r0>14];_r0=_r0[_r0>14]
_i=np.argmax(_r0);_top=_r0.max()
# keep the round bottom: start the axis one radius in, so union of circles gives the dome
_L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_ax,axis=0),axis=1))]
k0=int(np.argmin(np.abs(_L-44)));AX0=_ax[k0:];R0=np.maximum(_r0[k0:],0)-7.;R0[:3]=R0[2]
CY0=_c(_p['cy'],40)[2:];NB=len(AX0)
RC=np.interp(np.linspace(0,1,len(CY0)),[0,.12,.3,1],[13.5,10.,8.2,8.2]);R0[-14:]=np.minimum(R0[-14:],np.interp(np.arange(14),[0,13],[R0[-14],14.]))
CB0=_c(_p['cb'],50);RB=np.full(50,8.6)
SG=np.linspace(0,1,NB)
def prof(sq,bk):
    r=R0.copy();b=1-.40*sq*np.sin(np.pi*np.clip(SG*.85+.12,0,1))**.7 if not bk else 1-.13*sq*np.sin(np.pi*np.clip(SG*.9+.05,0,1))+.10*sq*np.exp(-((SG-.80)/.14)**2)
    return r*b
def bag(sq=0.,bk=0):
    P=np.concatenate([AX0,CY0]);R=np.concatenate([prof(sq,bk),RC]);return P,R
PLUG=np.array(CY0[3])   # where the small stone wedges
def dist(X,Y,P,R):
    """signed field (neg inside), index of nearest circle"""
    best=np.full(X.shape,1e9);ix=np.zeros(X.shape,int)
    for i in range(len(P)):
        d=np.hypot(X-P[i,0],Y-P[i,1])-R[i];k=d<best;best[k]=d[k];ix[k]=i
    return best,ix
