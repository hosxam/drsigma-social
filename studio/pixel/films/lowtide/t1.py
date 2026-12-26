import sys;sys.path.insert(0,'/home/claude/px/vid/lowtide')
import time;t0=time.time()
from scen import *
print('load',time.time()-t0)
R=[];T=lambda f:(lambda a,q:(R.append(q),print(round(time.time()-a,3))))(time.time(),f())
P=lambda t:.8;F=lambda t:.85-.6*ss(t,2,3)
T(lambda:bay(1.,1.));T(lambda:bay(2.,0.));T(lambda:roomside(3.,2,1.,F));T(lambda:nerves(1.,(0,0),.5,1.));T(lambda:nerves(1.,(1,1),1,1.));T(lambda:vessel(1.,0,1,1.,0));T(lambda:vessel(1.,1,0,1.,1.));T(lambda:lagoon(1.,1.,1.));T(lambda:lagoon(1.,.1,1.))
a=DEEP.copy();dial(a,150,150,80,.2,1.);clock(a,150,360,50,1,1.);R.append(a)
a=WALLB.copy();spr(a,(FACE['ana']['L'][0],FACE['ana']['m']),150,262);R.append(a);v,_=view(R[2],150,262,1.12);hud(v,2.6,lambda t:.3,F);R=[cv2.resize(r,(300,520),interpolation=0) for r in R]+[np.pad(v,((20,20),(15,15),(0,0)))]
cv2.imwrite('/home/claude/px/vid/lowtide/t/sc.png',np.concatenate([np.concatenate(R[:6],1),np.concatenate(R[6:],1)],0)[...,::-1])
