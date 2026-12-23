from parts import *
import time
fs=[lambda:sec(1.),lambda:sec(1.,.6,0,0,.0),lambda:sec(1.,1,1,1,1),lambda:duct(1.,0),lambda:duct(1.,4.5),lambda:duct(1.,7,.55),lambda:ride(1.,0,9),lambda:ride(1.3,1.5,3),lambda:skc(1.),lambda:skc(1.,.7,.0),lambda:skc(1,1,.8,.8,0,1),lambda:skc(1,1,1,1,.7,0),lambda:patch(1),lambda:patch(1,1,1,.8),lambda:her(1.),lambda:scan(1,.7),lambda:scope(1,1),lambda:CT0]
o=[]
for i,f in enumerate(fs):
    a=time.time();im=f();print(i,round((time.time()-a)*1000),end=' ');im=im[:900,:360];h=im.shape[0]
    if h>520:im=vw(im,186,300 if i else 450,1.12 if i else .75)[0]
    o.append(cv2.resize(im,(300,520),interpolation=0))
cv2.imwrite(HD_+'t/p.png',np.concatenate([np.concatenate(o[i:i+6],1) for i in(0,6,12)])[...,::-1])
