import sys;sys.path.insert(0,'/home/claude/px/vid/gout')
import time;t0=time.time()
from parts import *
print('load',time.time()-t0)
o=[bedside(.1,'fall',4),bedside(1,'fall',12),section(1,0),section(1,1,1),footzoom(1)]
a=bedded(0,20).copy();motes(a,1,0);wcell(a,110,170,1,0);wcell(a,200,170,1,1.);ndl(a,240,170,.3,60,5);b=bedded(1,20).copy();burst(b,150,170,.25);o+=[a,b]
t0=time.time();bedside(.3,'fall',4);print(time.time()-t0);t0=time.time();section(.3,1,1);print(time.time()-t0)
cv2.imwrite(D_+'p.png',np.concatenate(o,1)[...,::-1])
