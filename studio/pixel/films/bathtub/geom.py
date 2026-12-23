"""shared numbers of the bath world. unit u; camera pitch 18 deg from above, no yaw. screen y' = y cos - z sin"""
import numpy as np
PIT=np.radians(18.);CP,SP=np.cos(PIT),np.sin(PIT)
AX,BZ,NN,DP=1.02,.46,2.4,.72
DX=-.10;NX=(-.72,.52);RP=.075                       # drain x, niche x, pipe radius
MOUTH=(.30,.60,-.20);WH=(.80,.52,-.34);WR=.215     # spout mouth, wheel centre
WX0,WX1,WY0,WY1=-1.75,1.75,-3.85,1.95               # baked window (x, y')
ss_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
rr=lambda x,z:(np.abs(x/AX)**NN+np.abs(z/BZ)**NN)**(1/NN)
rimh=lambda x:.15*ss_(-np.asarray(x,float),.45,1.05)
def yin(x,z):
    """height of the inside of the bath above (x,z)"""
    r=np.clip(rr(x,z),0,1);return -DP+(DP+rimh(x))*(1-np.clip(1-r**2.9,0,1)**.5)
def sy(y,z=0.):return y*CP-z*SP
