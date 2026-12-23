from micr import *
print(DY,DX)
import time;t=time.time();L=[section(1,0,0,1),section(1,12,0,0),section(1,0,1,0,1),stacks(1,.2,150),stacks(1,4.6,120,gold=.6),stacks(1,4.6,220,cr=1,dead=0),stacks(1,4.6,230,cr=1,dead=1)];print((time.time()-t)/7);cv2.imwrite(D_+'p.png',np.concatenate(L,1)[...,::-1])
