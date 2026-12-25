import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sofachildren']
from scen import *
o=[face(1.,s,(0,-.6),1.,w)[60:420] for s,w in((0,.1),(1.,.1),(2.4,.1))]
cv2.imwrite(HERE+'t/f.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
