import sys;sys.path.insert(0,'/home/claude/px/vid/saltboy')
from scen import *
import time
t0=time.time();o=[]
w=WARD.copy();dial(w,20);baby(w,'well',0,1.);o.append(w)
o.append(grip(1,0));o.append(grip(1,1.))
w=WARD.copy();baby(w,'limp',0,1.,cold=.6);cold(w,1,1.);mom(w,250,520,0,o=.8,wo=1.,g=(.2,-.2));o.append(w)
w=SHEET.copy();baby(w,'face',2,1.,cold=.3);dribble(w,.5,180,285);o.append(w)
o.append(gland(1,1.));o.append(factory(8.));o.append(factory(12.,stop=8.,worker=False,helm=1.,look=1.));o.append(factory(16.,stop=8.,worker=False,pile=1,spill=1.,mph=300))
o.append(kidney(2,90,0,.4));o.append(kidney(2,120,200,1.,1.));o.append(tub(1));o.append(tub(1,1.,1.));o.append(blood(1,1.,.3));o.append(blood(1,1.,.3,1.));o.append(cots(1,1.));o.append(cots(1,1.,1.))
w=LAB.copy();tubef(w,150,260,.8,1.,1.,na=.3,k=1.);o.append(w)
w=LAB.copy();bag(w,90,170,.8,1.);syr(w,200,300,.3);o.append(w)
w=LAB.copy();meter(w,150,250,1.1,1.,1);o.append(w);o.append(heel(1,0,1.4,1.));print(time.time()-t0)
o+=[o[0]*0]*3
cv2.imwrite('/home/claude/px/vid/saltboy/t/s1.png',np.concatenate([np.concatenate(o[i:i+8],1) for i in(0,8,16)],0)[...,::-1])
