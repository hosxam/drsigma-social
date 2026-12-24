import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
from scen2 import *
import time
D='/home/claude/px/vid/stillpond/t/'
def midf(t,**k):im=MID.im.copy();MID.river(im,t);MID.cells(im,t);return im
o=[];t0=time.time()
a=midf(1.);o.append(a);a=midf(1.2);o.append(MID.warp(a,1.2,shiver=1));a=midf(1.2);o.append(MID.warp(a,1.2,sq=.9))
a=NEAR.im.copy();NEAR.river(a,1.);NEAR.cells(a,1.);o.append(a.copy())
a=NEAR.im.copy();NEAR.river(a,1.);NEAR.cells(a,1.,dark=1.);NEAR.tint(a,.3);fibrin(a,1.);o.append(NEAR.warp(a,1.,shiver=1))
a=NEAR.im.copy();NEAR.river(a,1.);NEAR.cells(a,1.,dark=1.);clot(a,*CP,.8,10);o.append(a)
print(time.time()-t0)
cv2.imwrite(D+'s3.png',np.concatenate(o,1)[...,::-1])
g=glass(1.,.8);h=head(1.,1.,1.,True);h2=head(1.,.3)
q=[viewL(g,300,520,.5)[0],viewL(g,310,600,1.6)[0],viewL(h2,290,900,1.)[0],viewL(h,330,240,.85)[0],viewL(h,350,200,1.5)[0]]
print(ST,KST,time.time()-t0);cv2.imwrite(D+'s4.png',np.concatenate(q,1)[...,::-1])
