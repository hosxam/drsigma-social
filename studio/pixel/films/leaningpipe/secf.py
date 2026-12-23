"""geometry of the long cut: one pipe from the liver's gate, through the head of the pancreas, into the bowel. 300 x 860"""
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
TW,TH=300,860
C0=np.array([(152,-30),(148,70),(146,160),(150,250),(163,350),(174,450),(178,540),(170,610),(146,664),(112,694),(74,706)],float)
MY,MX=545.,240.                       # centre of the growth
_l=np.r_[0,np.cumsum(np.hypot(*np.diff(C0,axis=0).T))];_l/=_l[-1];N_=170;S_=np.linspace(0,1,N_)
_cx,_cy=CubicSpline(_l,C0[:,0]),CubicSpline(_l,C0[:,1])
BX,BY=_cx(S_),_cy(S_)
def pipe(g):
    """centre line and radius for growth g 0..1 : pushed left and narrowed from the right, swollen above"""
    w=np.exp(-((BY-MY)/62.)**2)*(BX>120);r=17.+0*BY;up=1/(1+np.exp((BY-(MY-70))/22.));r=r+15.*g**1.2*up;r=np.where(S_>.93,r-3*(S_-.93)/.07,r);R0=r.copy()
    rr=r*(1-w*np.clip(g*1.02-.06,0,1)*.90);rr=np.maximum(rr,1.6);x=BX-(R0-rr)*1.0*w-g*13*w;return np.stack([x,BY],1),rr
def growth(g):return 6+66*g**.8
