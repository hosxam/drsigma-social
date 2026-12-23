from scen import *
import time
def T(n,f):t=time.time();r=f();print(n,round(time.time()-t,3));return r if not isinstance(r,tuple) else r[0]
def hk(t):im=legs(t);hookcup(im,t,.25);return im
o=[T('hk',lambda:hk(.05)),T('hk2',lambda:hk(.5)),T('boy',lambda:boy(1.)),T('st',lambda:stairs(.7)),T('lens',lambda:lens(1,0)),T('clot',lambda:lens(1,.9)),
T('v0',lambda:vessel(1,.5)),T('v1',lambda:vessel(3,1,1,1,.7,1,1)),T('ank',lambda:ankle(1,.3)),T('gut',lambda:torso(1,0,.3)),T('kid',lambda:torso(1,0,.3,0,1)),T('kidney',lambda:kidney(1,1)),T('f0',lambda:filt(1)),T('f1',lambda:filt(4,1,1,1))]
R=[np.concatenate(o[i:i+7],1) for i in(0,7)];cv2.imwrite(D_+'t/s.png',np.concatenate(R,0)[...,::-1])
