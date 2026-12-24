import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
from scen import *
import time
D='/home/claude/px/vid/stillpond/t/'
t0=time.time();o=[garden(0.,None,'up0',1.),garden(.4,.3,'f2'),garden(.6,.5,'f3'),garden(1.5,1.4,'l3'),face(.3),falaj(1.),wrist(1.5)[0]];print(time.time()-t0)
o=[viewL(a,150,260,1.1)[0] for a in o]
pulsebox(o[6],9,0);pouchbox(o[5],9,0,0.);pouchbox(o[4],9,0,1.)
cv2.imwrite(D+'s1.png',np.concatenate(o[:4],1)[...,::-1].repeat(2,0).repeat(2,1));cv2.imwrite(D+'s2.png',np.concatenate(o[4:],1)[...,::-1].repeat(2,0).repeat(2,1))
