"""geometry of the shared exit, 440 x 680. screen left = his right. bile pipe comes from above, pancreas pipe from the right, one door into the bowel at lower left"""
import numpy as np
from scipy.interpolate import CubicSpline
TW,TH=440,680
def spl(P,n):
    P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return CubicSpline(l/l[-1],P)(np.linspace(0,1,n))
MEET=(196.,372.);DOOR=(127.,462.)
CB=spl([(236,-30),(232,60),(240,150),(236,240),(222,310),MEET],110)
PD=spl([(470,196),(400,214),(340,262),(286,300),(236,340),MEET],110)
CH=spl([MEET,(180,396),(160,424),DOOR],40)
SIDE=[(18,(350,122),4.2),(30,(412,330),4.6),(48,(322,176),4.),(62,(318,392),4.4)]     # little ducts (index on PD, end, radius)
STONE=(160.,420.);SR=19.
def rcb(d):return np.linspace(16.5,18.5,110)*(1+.26*d)
def rpd(d):return np.linspace(12.5,15.5,110)*(1+.42*d)
def rch(d):
    u=np.linspace(0,1,40);r=np.interp(u,[0,.3,.62,.86,1],[19.,20.5,19.5,11.,9.5]);return r*(1+.20*d*(u<.7))+(.0*u)
def sidep(i,e):
    a=PD[i];b=np.array(e,float);m=(a+b)/2+np.array([b[1]-a[1],a[0]-b[0]])*.14;t=np.linspace(0,1,26)[:,None];return a*(1-t)**2+2*m*t*(1-t)+b*t*t
def pt(P,u):
    j=np.clip(u,0,1)*(len(P)-1);k=int(min(j,len(P)-2));return P[k]*(1-(j-k))+P[k+1]*(j-k)
